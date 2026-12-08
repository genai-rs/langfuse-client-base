# \OrganizationModelsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**organization_models_delete**](OrganizationModelsApi.md#organization_models_delete) | **DELETE** /api/public/organizations/models/{id} | 
[**organization_models_get**](OrganizationModelsApi.md#organization_models_get) | **GET** /api/public/organizations/models/{id} | 
[**organization_models_list**](OrganizationModelsApi.md#organization_models_list) | **GET** /api/public/organizations/models | 
[**organization_models_upsert**](OrganizationModelsApi.md#organization_models_upsert) | **PUT** /api/public/organizations/models | 



## organization_models_delete

> models::DeleteOrganizationModelResponse organization_models_delete(id, options)


Delete a model definition of the organization. Requires an organization-scoped API key.  Models maintained by Langfuse cannot be deleted; override one by creating an organization model with the same `modelName`. A deleted model's id does not come back if you create the name again, so observations that referenced the old id no longer resolve to a model.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
organization_models_delete().configuration(&configuration).id(..).options(&options).call().await
```

### Return type

[**models::DeleteOrganizationModelResponse**](DeleteOrganizationModelResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## organization_models_get

> models::OrganizationModel organization_models_get(id, options)


Get one model definition of the organization, or one maintained by Langfuse. Requires an organization-scoped API key.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
organization_models_get().configuration(&configuration).id(..).options(&options).call().await
```

### Return type

[**models::OrganizationModel**](OrganizationModel.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## organization_models_list

> models::PaginatedOrganizationModels organization_models_list(page, limit, scope, search, options)


List the model definitions of the organization. Requires an organization-scoped API key.  Returns the organization's own models by default. Pass `scope=LANGFUSE` for the read-only definitions Langfuse maintains, or `scope=ALL` for both. Results are ordered by scope (organization first), then `modelName`.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**page** | Option<**i64**> | Page number, starts at 1. |  |
**limit** | Option<**i64**> | Number of items per page. Maximum 100, default 50. |  |
**scope** | Option<[**OrganizationModelScopeFilter**](OrganizationModelScopeFilter.md)> | Which definitions to return. Defaults to `ORGANIZATION`. |  |
**search** | Option<**String**> | Case-insensitive substring match on `modelName`. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
organization_models_list().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::PaginatedOrganizationModels**](PaginatedOrganizationModels.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## organization_models_upsert

> models::OrganizationModel organization_models_upsert(upsert_organization_model_request, options)


Create the organization's model with this `modelName`, or fully replace it. Requires an organization-scoped API key.  Returns `201` with the created model when no organization model has this `modelName`, and `200` with the replaced model otherwise; the id stays the same across replaces. A tokenizer set on the model in the organization settings is kept. Organization models apply to every project of the organization that has no project model matching the same observation. Using the `modelName` of a Langfuse model overrides it.  Changes apply to observations ingested after the write, typically within about 10 seconds. Costs of earlier observations are not recalculated. Pricing tier ids change on every write.  Organization API keys currently allow every organization action, not only model management.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**upsert_organization_model_request** | [**UpsertOrganizationModelRequest**](UpsertOrganizationModelRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
organization_models_upsert().configuration(&configuration).upsert_organization_model_request(..).options(&options).call().await
```

### Return type

[**models::OrganizationModel**](OrganizationModel.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

