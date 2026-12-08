# PromptMetaV3

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **String** |  | 
**r#type** | [**models::PromptType**](PromptType.md) |  | 
**tags** | **Vec<String>** | Tags of the prompt. Tags are shared across all versions. | 
**latest_version** | **i64** |  | 
**latest_version_created_at** | **jiff::Timestamp** |  | 
**production_version** | Option<**i64**> | Version assigned the production label, or null when no version is assigned. | 
**production_version_created_at** | Option<**jiff::Timestamp**> | Creation time of the production version, or null when no version is assigned. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


