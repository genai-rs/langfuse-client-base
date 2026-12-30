# \AuditLogExportApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**audit_log_export_delete_audit_log_export**](AuditLogExportApi.md#audit_log_export_delete_audit_log_export) | **DELETE** /api/public/organizations/audit-log-export | 
[**audit_log_export_get_audit_log_export**](AuditLogExportApi.md#audit_log_export_get_audit_log_export) | **GET** /api/public/organizations/audit-log-export | 
[**audit_log_export_upsert_audit_log_export**](AuditLogExportApi.md#audit_log_export_upsert_audit_log_export) | **PUT** /api/public/organizations/audit-log-export | 



## audit_log_export_delete_audit_log_export

> models::BlobStorageIntegrationDeletionResponse audit_log_export_delete_audit_log_export(options)


Delete the audit log export of the organization (requires organization-scoped API key). Returns 404 when the organization has none.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
audit_log_export_delete_audit_log_export().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::BlobStorageIntegrationDeletionResponse**](BlobStorageIntegrationDeletionResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## audit_log_export_get_audit_log_export

> models::AuditLogExportResponse audit_log_export_get_audit_log_export(options)


Get the audit log export of the organization (requires organization-scoped API key). Returns 404 when the organization has none.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
audit_log_export_get_audit_log_export().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::AuditLogExportResponse**](AuditLogExportResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## audit_log_export_upsert_audit_log_export

> models::AuditLogExportResponse audit_log_export_upsert_audit_log_export(upsert_audit_log_export_request, options)


Create or update the audit log export of the organization (requires organization-scoped API key). The export writes the audit log events of the organization and all of its projects to the configured bucket. Requires the audit-logs and scheduled-blob-exports entitlements.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**upsert_audit_log_export_request** | [**UpsertAuditLogExportRequest**](UpsertAuditLogExportRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
audit_log_export_upsert_audit_log_export().configuration(&configuration).upsert_audit_log_export_request(..).options(&options).call().await
```

### Return type

[**models::AuditLogExportResponse**](AuditLogExportResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

