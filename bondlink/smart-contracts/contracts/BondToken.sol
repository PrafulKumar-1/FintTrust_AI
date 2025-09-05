// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

// This is a simplified representation demonstrating the core concept of a permissioned token.
// A full ERC-1400 implementation is more complex and would typically involve inheriting
// from a standard library implementation of interfaces like IERC1400.
interface IERC1400 {
    function canTransfer(address to, uint256 value) external view returns (bool);
}

contract BondToken is ERC20, Ownable, IERC1400 {
    mapping(address => bool) private _kycVerified;
    string public bondISIN;

    constructor(
        string memory _name,
        string memory _symbol,
        string memory _isin,
        uint256 initialSupply
    ) ERC20(_name, _symbol) Ownable(msg.sender) {
        bondISIN = _isin;
        if (initialSupply > 0) {
            _mint(owner(), initialSupply);
        }
    }

    function setKycStatus(address account, bool status) public onlyOwner {
        _kycVerified[account] = status;
    }

    function setMultipleKycStatuses(address calldata accounts, bool status) public onlyOwner {
        for (uint i = 0; i < accounts.length; i++) {
            _kycVerified[accounts[i]] = status;
        }
    }

    function isKycVerified(address account) public view returns (bool) {
        return _kycVerified[account];
    }

    // ERC-1400 compliance check function
    function canTransfer(address to, uint256 value) public view override returns (bool) {
        // The sender is implicitly msg.sender
        return _kycVerified[msg.sender] && _kycVerified[to];
    }

    // Override the standard ERC20 transfer functions to include compliance checks
    function _beforeTokenTransfer(address from, address to, uint256 amount) internal virtual override {
        super._beforeTokenTransfer(from, to, amount);

        // Allow minting (from address(0)) and burning (to address(0)) without KYC checks
        if (from == address(0) |

| to == address(0)) {
            return;
        }

        require(canTransfer(to, amount), "ERC1400: Transfer not allowed, KYC check failed");
    }

    function issue(address to, uint256 amount) public onlyOwner {
        require(isKycVerified(to), "Recipient must be KYC verified to receive tokens");
        _mint(to, amount);
    }
}