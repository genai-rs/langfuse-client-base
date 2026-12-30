# AuditLogExportResponse

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  | 
**org_id** | **String** |  | 
**r#type** | [**models::BlobStorageIntegrationType**](BlobStorageIntegrationType.md) |  | 
**bucket_name** | **String** |  | 
**endpoint** | Option<**String**> |  | 
**region** | **String** |  | 
**auth_type** | [**models::BlobStorageIntegrationAuthType**](BlobStorageIntegrationAuthType.md) |  | 
**access_key_id** | Option<**String**> |  | 
**role_arn** | Option<**String**> | IAM role Langfuse assumes. May be set while `authType` is `ACCESS_KEYS` if the export used `ROLE_ARN` before. | 
**external_id** | Option<**String**> | External ID Langfuse passes when assuming `roleArn`. Require it in the role's trust policy with an `sts:ExternalId` condition. Null until the export first uses `ROLE_ARN`. | 
**cross_account_role_arn** | Option<**String**> | Langfuse role that must be trusted by `roleArn`. Null when the deployment does not support IAM role auth or the organization is not on an Enterprise plan. | 
**prefix** | **String** |  | 
**export_frequency** | [**models::BlobStorageExportFrequency**](BlobStorageExportFrequency.md) |  | 
**enabled** | **bool** |  | 
**force_path_style** | **bool** |  | 
**file_type** | [**models::BlobStorageIntegrationFileTypeResponse**](BlobStorageIntegrationFileTypeResponse.md) |  | 
**export_mode** | [**models::BlobStorageExportMode**](BlobStorageExportMode.md) |  | 
**export_start_date** | Option<**jiff::Timestamp**> |  | 
**compressed** | **bool** |  | 
**export_field_groups** | [**Vec<models::AuditLogExportFieldGroup>**](AuditLogExportFieldGroup.md) | Optional column groups included in each exported event. | 
**sync_status** | [**models::BlobStorageSyncStatus**](BlobStorageSyncStatus.md) |  | 
**next_sync_at** | Option<**jiff::Timestamp**> |  | 
**last_sync_at** | Option<**jiff::Timestamp**> | End of the last exported time window, on the time Langfuse stored the events. Exports run with a 20-minute lag buffer. Null if the export has never run. | 
**last_error** | Option<**String**> | Raw error message from the storage provider (S3/Azure/GCS) if the last export failed. Cleared on successful export. | 
**last_error_at** | Option<**jiff::Timestamp**> | When the last error occurred. Cleared on successful export. | 
**created_at** | **jiff::Timestamp** |  | 
**updated_at** | **jiff::Timestamp** |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


