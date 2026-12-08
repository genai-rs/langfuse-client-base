# CreateChatPromptRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **String** | The full prompt name, including any folder path, with at most 255 characters. | 
**prompt** | [**Vec<models::ChatMessageWithPlaceholders>**](ChatMessageWithPlaceholders.md) |  | 
**config** | Option<**serde_json::Value**> |  | [optional]
**r#type** | [**models::CreateChatPromptType**](CreateChatPromptType.md) |  | 
**labels** | Option<**Vec<String>**> | List of deployment labels of this prompt version. At most 4000 labels, counting the \"latest\" label Langfuse adds. | [optional]
**tags** | Option<**Vec<String>**> | List of tags to apply to all versions of this prompt. At most 200 tags. | [optional]
**commit_message** | Option<**String**> | Commit message for this prompt version. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


