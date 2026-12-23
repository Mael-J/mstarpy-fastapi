def convert_nullable_schemas(schema):
    """Convert OpenAPI 3.1 nullable anyOf schemas to OpenAPI 3.0."""

    if isinstance(schema, dict):
        # Recursively process nested objects
        for key, value in list(schema.items()):
            schema[key] = convert_nullable_schemas(value)

        if "anyOf" in schema:
            variants = schema["anyOf"]

            null_variants = [
                v for v in variants
                if isinstance(v, dict) and v.get("type") == "null"
            ]

            non_null_variants = [
                v for v in variants
                if not (isinstance(v, dict) and v.get("type") == "null")
            ]

            # Convert anyOf [type, null] into nullable: true
            if len(null_variants) == 1 and len(non_null_variants) == 1:
                variant = non_null_variants[0]

                metadata = {
                    k: v for k, v in schema.items()
                    if k != "anyOf"
                }

                if "$ref" in variant:
                    # All referenced schemas in this file are objects
                    schema = {
                        **metadata,
                        "type": "object",
                        "nullable": True,
                        "allOf": [variant]
                    }
                else:
                    schema = {
                        **variant,
                        **metadata,
                        "nullable": True
                    }

    elif isinstance(schema, list):
        return [
            convert_nullable_schemas(item)
            for item in schema
        ]

    return schema