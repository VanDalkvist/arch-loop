import { readFileSync } from "node:fs";
import { createReceiptValidator } from "../modules/receipt-validation/index.ts";

const args = process.argv.slice(2);
if (args.length !== 1) {
  console.error("Usage: npm run validate:receipt -- <receipt.json>");
  process.exitCode = 2;
} else {
  try {
    const schema = JSON.parse(readFileSync(
      new URL("../skills/arch-review/references/review.schema.json", import.meta.url), "utf8",
    ));
    const receipt: unknown = JSON.parse(readFileSync(args[0], "utf8"));
    const result = createReceiptValidator(schema)(receipt);
    console.log(JSON.stringify({ kind: "receipt-structure", ...result }));
    process.exitCode = result.valid ? 0 : 1;
  } catch (error) {
    console.error(error instanceof Error ? error.message : String(error));
    process.exitCode = 2;
  }
}
