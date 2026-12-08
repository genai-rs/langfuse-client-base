# UpsertLlmConnectionRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **String** | Provider name (e.g., 'openai', 'my-gateway'). Must be unique in project, used for upserting. | 
**adapter** | [**models::LlmAdapter**](LlmAdapter.md) |  | 
**secret_key** | **String** | Secret key for the LLM API. | 
**base_url** | Option<**String**> | Custom base URL for the LLM API | [optional]
**custom_models** | Option<**Vec<String>**> | List of custom model names | [optional]
**with_default_models** | Option<**bool**> | Whether to include default models. Default is true. | [optional]
**extra_headers** | Option<**std::collections::HashMap<String, String>**> | Extra headers to send with requests | [optional]
**config** | Option<**std::collections::HashMap<String, serde_json::Value>**> | Adapter-specific configuration. Validation rules: - **Bedrock**: Required. Must be `{\"region\": \"<aws-region>\"}` (e.g., `{\"region\":\"us-east-1\"}`)   Optionally add `\"customModelConfig\": {\"<custom model>\": {\"modelFamily\": \"anthropic\"}}` to mark custom models, such as application inference profile ARNs, whose id does not show that they run an Anthropic model. - **OpenAI**: Optional. If provided, must be `{\"useResponsesApi\": <boolean>}` to control whether Langfuse routes calls through OpenAI's Responses API. - **VertexAI**: Optional. If provided, must be `{\"location\": \"<gcp-location>\"}` (e.g., `{\"location\":\"us-central1\"}`) - **Other adapters**: Not supported. Omit this field or set to null. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


