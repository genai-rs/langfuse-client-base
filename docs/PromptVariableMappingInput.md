# PromptVariableMappingInput

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**variable** | **String** | Prompt variable name without braces.  Example: for the prompt `Judge {{input}} against {{output}}`, use `input` and `output`. | 
**source** | [**models::PromptVariableMappingSource**](PromptVariableMappingSource.md) |  | 
**json_path** | Option<**String**> | Optional JSONPath selector applied to the selected source before it is passed to the evaluator prompt.  Requirements: - Must start with `$` - Must be a syntactically valid JSONPath expression - Must not use negative indices such as `$[-1]`; use a slice such as `$[-1:]` - Most useful with `source=metadata` or `source=threads` | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


