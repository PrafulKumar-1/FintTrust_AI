const hre = require("hardhat");

async function main() {
  const initialSupply = hre.ethers.utils.parseUnits("100000", 8); // Example: 100,000 tokens with 8 decimals

  const BondToken = await hre.ethers.getContractFactory("BondToken");
  const bondToken = await BondToken.deploy(
    "Reliance Industries 8.5% 2030", // Token Name
    "REL30", // Token Symbol
    "INE002A08509", // Bond ISIN
    initialSupply
  );

  await bondToken.deployed();

  console.log(`BondToken deployed to: ${bondToken.address}`);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});