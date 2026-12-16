import Ajv2020 from "ajv/dist/2020.js";
import type { AnySchema, ErrorObject } from "ajv";

export type ReceiptValidation = {
  valid: boolean;
  errors: ErrorObject[];
};

/** Compile the source-owned schema once. No filesystem, CLI or catalog discovery. */
export function createReceiptValidator(schema: AnySchema) {
  // Standard JSON Schema semantics: condition subschemas inherit the parent type.
  const ajv = new Ajv2020({
    strictTypes: false,
    strictRequired: false,
    allErrors: true,
    validateSchema: true,
  });
  const validate = ajv.compile(schema);
  return (receipt: unknown): ReceiptValidation => {
    const valid = validate(receipt) === true;
    return { valid, errors: structuredClone(validate.errors ?? []) };
  };
}
