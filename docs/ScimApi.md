# \ScimApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**scim_create_group**](ScimApi.md#scim_create_group) | **POST** /api/public/scim/Groups | 
[**scim_create_user**](ScimApi.md#scim_create_user) | **POST** /api/public/scim/Users | 
[**scim_delete_group**](ScimApi.md#scim_delete_group) | **DELETE** /api/public/scim/Groups/{groupId} | 
[**scim_delete_user**](ScimApi.md#scim_delete_user) | **DELETE** /api/public/scim/Users/{userId} | 
[**scim_get_group**](ScimApi.md#scim_get_group) | **GET** /api/public/scim/Groups/{groupId} | 
[**scim_get_resource_types**](ScimApi.md#scim_get_resource_types) | **GET** /api/public/scim/ResourceTypes | 
[**scim_get_schemas**](ScimApi.md#scim_get_schemas) | **GET** /api/public/scim/Schemas | 
[**scim_get_service_provider_config**](ScimApi.md#scim_get_service_provider_config) | **GET** /api/public/scim/ServiceProviderConfig | 
[**scim_get_user**](ScimApi.md#scim_get_user) | **GET** /api/public/scim/Users/{userId} | 
[**scim_list_groups**](ScimApi.md#scim_list_groups) | **GET** /api/public/scim/Groups | 
[**scim_list_users**](ScimApi.md#scim_list_users) | **GET** /api/public/scim/Users | 
[**scim_patch_group**](ScimApi.md#scim_patch_group) | **PATCH** /api/public/scim/Groups/{groupId} | 
[**scim_patch_user**](ScimApi.md#scim_patch_user) | **PATCH** /api/public/scim/Users/{userId} | 
[**scim_replace_group**](ScimApi.md#scim_replace_group) | **PUT** /api/public/scim/Groups/{groupId} | 
[**scim_replace_user**](ScimApi.md#scim_replace_user) | **PUT** /api/public/scim/Users/{userId} | 



## scim_create_group

> models::ScimGroup scim_create_group(scim_group_request, options)


Create a group in the organization (requires organization-scoped API key)

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**scim_group_request** | [**ScimGroupRequest**](ScimGroupRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_create_group().configuration(&configuration).scim_group_request(..).options(&options).call().await
```

### Return type

[**models::ScimGroup**](ScimGroup.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_create_user

> models::ScimUser scim_create_user(scim_create_user_request, options)


Create a new user in the organization (requires organization-scoped API key)

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**scim_create_user_request** | [**ScimCreateUserRequest**](ScimCreateUserRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_create_user().configuration(&configuration).scim_create_user_request(..).options(&options).call().await
```

### Return type

[**models::ScimUser**](ScimUser.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_delete_group

> serde_json::Value scim_delete_group(group_id, options)


Delete a group from the organization (requires organization-scoped API key)

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**group_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_delete_group().configuration(&configuration).group_id(..).options(&options).call().await
```

### Return type

**serde_json::Value**

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_delete_user

> serde_json::Value scim_delete_user(user_id, options)


Remove a user from the organization (requires organization-scoped API key). Note that this only removes the user from the organization but does not delete the user entity itself.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**user_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_delete_user().configuration(&configuration).user_id(..).options(&options).call().await
```

### Return type

**serde_json::Value**

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_get_group

> models::ScimGroup scim_get_group(group_id, excluded_attributes, options)


Get a specific group by ID (requires organization-scoped API key)

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**group_id** | **String** |  | [required] |
**excluded_attributes** | Option<**String**> | Comma-separated attributes to leave out of the response. Pass `members` to omit group members. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_get_group().configuration(&configuration).group_id(..).options(&options).call().await
```

### Return type

[**models::ScimGroup**](ScimGroup.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_get_resource_types

> models::ResourceTypesResponse scim_get_resource_types(options)


Get SCIM Resource Types (requires organization-scoped API key)

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_get_resource_types().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ResourceTypesResponse**](ResourceTypesResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_get_schemas

> models::SchemasResponse scim_get_schemas(options)


Get SCIM Schemas (requires organization-scoped API key)

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_get_schemas().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::SchemasResponse**](SchemasResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_get_service_provider_config

> models::ServiceProviderConfig scim_get_service_provider_config(options)


Get SCIM Service Provider Configuration (requires organization-scoped API key)

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_get_service_provider_config().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ServiceProviderConfig**](ServiceProviderConfig.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_get_user

> models::ScimUser scim_get_user(user_id, options)


Get a specific user by ID (requires organization-scoped API key)

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**user_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_get_user().configuration(&configuration).user_id(..).options(&options).call().await
```

### Return type

[**models::ScimUser**](ScimUser.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_list_groups

> models::ScimGroupsListResponse scim_list_groups(filter, start_index, count, excluded_attributes, options)


List groups in the organization (requires organization-scoped API key)

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**filter** | Option<**String**> | Filter expression. Supported are `displayName eq \"value\"` and `externalId eq \"value\"`. |  |
**start_index** | Option<**i64**> | 1-based index of the first result to return (default 1) |  |
**count** | Option<**i64**> | Maximum number of results to return (default and maximum 100) |  |
**excluded_attributes** | Option<**String**> | Comma-separated attributes to leave out of the response. Pass `members` to omit group members. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_list_groups().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ScimGroupsListResponse**](ScimGroupsListResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_list_users

> models::ScimUsersListResponse scim_list_users(filter, start_index, count, options)


List users in the organization (requires organization-scoped API key)

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**filter** | Option<**String**> | Filter expression (e.g. userName eq \"value\") |  |
**start_index** | Option<**i64**> | 1-based index of the first result to return (default 1) |  |
**count** | Option<**i64**> | Maximum number of results to return (default 100) |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_list_users().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::ScimUsersListResponse**](ScimUsersListResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_patch_group

> models::ScimGroup scim_patch_group(group_id, scim_patch_request, excluded_attributes, options)


Update a group with a SCIM PatchOp (requires organization-scoped API key). Supports `add`, `remove` and `replace` on `members`, `displayName` and `externalId`, `remove` on `members[value eq \"<userId>\"]`, and operations without a path whose value is a partial group.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**group_id** | **String** |  | [required] |
**scim_patch_request** | [**ScimPatchRequest**](ScimPatchRequest.md) |  | [required] |
**excluded_attributes** | Option<**String**> | Comma-separated attributes to leave out of the response. Pass `members` to omit group members. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_patch_group().configuration(&configuration).group_id(..).scim_patch_request(..).options(&options).call().await
```

### Return type

[**models::ScimGroup**](ScimGroup.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_patch_user

> models::ScimUser scim_patch_user(user_id, scim_patch_request, options)


Update a user's organization membership with a SCIM PatchOp (requires organization-scoped API key). Acts on `active` and `roles` in `add` or `replace` operations, set with a `path` or a pathless object value; other attributes and `remove` operations are ignored. `active: true` adds the user to the organization with the `NONE` role if they are not a member yet, `roles` sets the organization role, and `active: false` removes the user and returns 204 No Content.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**user_id** | **String** |  | [required] |
**scim_patch_request** | [**ScimPatchRequest**](ScimPatchRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_patch_user().configuration(&configuration).user_id(..).scim_patch_request(..).options(&options).call().await
```

### Return type

[**models::ScimUser**](ScimUser.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_replace_group

> models::ScimGroup scim_replace_group(group_id, scim_group_request, excluded_attributes, options)


Replace a group's display name, external ID and members (requires organization-scoped API key). Members not listed are removed from the group.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**group_id** | **String** |  | [required] |
**scim_group_request** | [**ScimGroupRequest**](ScimGroupRequest.md) |  | [required] |
**excluded_attributes** | Option<**String**> | Comma-separated attributes to leave out of the response. Pass `members` to omit group members. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_replace_group().configuration(&configuration).group_id(..).scim_group_request(..).options(&options).call().await
```

### Return type

[**models::ScimGroup**](ScimGroup.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## scim_replace_user

> models::ScimUser scim_replace_user(user_id, scim_replace_user_request, options)


Replace a user's organization membership (requires organization-scoped API key). `active: true` adds the user to the organization, `active: false` removes them. When `roles` is set, the first valid role is applied to the membership; when it is omitted, an existing membership keeps its role and a new one gets the `NONE` role. A request that sends `roles` without `active` updates the role of an existing member. Other user attributes are ignored.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**user_id** | **String** |  | [required] |
**scim_replace_user_request** | [**ScimReplaceUserRequest**](ScimReplaceUserRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
scim_replace_user().configuration(&configuration).user_id(..).scim_replace_user_request(..).options(&options).call().await
```

### Return type

[**models::ScimUser**](ScimUser.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

