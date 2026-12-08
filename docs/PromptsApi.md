# \PromptsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**prompts_create**](PromptsApi.md#prompts_create) | **POST** /api/public/v2/prompts | 
[**prompts_delete**](PromptsApi.md#prompts_delete) | **DELETE** /api/public/v2/prompts/{promptName} | 
[**prompts_get**](PromptsApi.md#prompts_get) | **GET** /api/public/v2/prompts/{promptName} | 
[**prompts_list**](PromptsApi.md#prompts_list) | **GET** /api/public/v2/prompts | 
[**prompts_list_v3**](PromptsApi.md#prompts_list_v3) | **GET** /api/public/v3/prompts | 



## prompts_create

> models::Prompt prompts_create(create_prompt_request, options)


Create a new version for the prompt with the given `name`

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**create_prompt_request** | [**CreatePromptRequest**](CreatePromptRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
prompts_create().configuration(&configuration).create_prompt_request(..).options(&options).call().await
```

### Return type

[**models::Prompt**](Prompt.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## prompts_delete

> prompts_delete(prompt_name, label, version, options)


Delete prompt versions. If neither version nor label is specified, all versions of the prompt are deleted.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**prompt_name** | **String** | The name of the prompt | [required] |
**label** | Option<**String**> | Optional label to filter deletion. If specified, deletes all prompt versions that have this label. |  |
**version** | Option<**i64**> | Optional version to filter deletion. If specified, deletes only this specific version of the prompt. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
prompts_delete().configuration(&configuration).prompt_name(..).options(&options).call().await
```

### Return type

 (empty response body)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## prompts_get

> models::Prompt prompts_get(prompt_name, version, label, resolve, options)


Get a prompt

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**prompt_name** | **String** | The name of the prompt. If the prompt is in a folder (e.g., \"folder/subfolder/prompt-name\"),  the folder path must be URL encoded. | [required] |
**version** | Option<**i64**> | Version of the prompt to be retrieved. |  |
**label** | Option<**String**> | Label of the prompt to be retrieved. Defaults to \"production\" if no label or version is set. |  |
**resolve** | Option<**bool**> | Resolve prompt dependencies before returning the prompt. Defaults to `true`. Set to `false` to return the raw stored prompt with dependency tags intact. This bypasses prompt caching and is intended for debugging or one-off jobs, not production runtime fetches. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
prompts_get().configuration(&configuration).prompt_name(..).options(&options).call().await
```

### Return type

[**models::Prompt**](Prompt.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## prompts_list

> models::PromptMetaListResponse prompts_list(name, label, tag, page, limit, from_updated_at, to_updated_at, filter, options)


**Deprecated:** This endpoint will be removed in the next major Langfuse version. Use `GET /api/public/v3/prompts` instead.  Get a list of prompt names with versions and labels

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**name** | Option<**String**> |  |  |
**label** | Option<**String**> |  |  |
**tag** | Option<**String**> |  |  |
**page** | Option<**i64**> | page number, starts at 1 |  |
**limit** | Option<**i64**> | limit of items per page, between 1 and 100. Defaults to 10. |  |
**from_updated_at** | Option<**jiff::Timestamp**> | Optional filter to only include prompt versions created/updated on or after a certain datetime (ISO 8601) |  |
**to_updated_at** | Option<**jiff::Timestamp**> | Optional filter to only include prompt versions created/updated before a certain datetime (ISO 8601) |  |
**filter** | Option<**String**> | JSON string containing an array of filter conditions, combined with AND. When provided, this takes precedence over name, version, label, tag, fromUpdatedAt, and toUpdatedAt. An empty array applies no filters. Project scoping and pagination always apply.  Each condition requires `type`, `column`, `operator`, and `value`. Supported types and columns: - `string`: `id`, `name`, `type`. Operators: `=`, `contains`, `does not contain`, `starts with`, `ends with`, `is not empty`. - `stringOptions`: `id`, `name`, `type`. Operators: `any of`, `none of`. Value: non-empty string array. - `number`: `version`. Operators: `=`, `>`, `<`, `>=`, `<=`. Value: number. - `datetime`: `createdAt`, `updatedAt`. Operators: `>`, `<`, `>=`, `<=`. Value: ISO 8601 timestamp. - `arrayOptions`: `labels`, `tags`. Operators: `any of`, `all of`, `none of`. Value: non-empty string array. - `stringObject`: `config`. Requires an additional `key` field. Operators: `=`, `contains`, `does not contain`, `starts with`, `ends with`, `is set`, `is not set`. Value: string (use an empty string for key-presence operators).  String equality is case-sensitive. String search operators use case-insensitive SQL pattern matching: `%` matches any sequence and `_` matches a single character. A backslash escapes these characters; JSON-escape the backslash in the filter value. Asterisks are literal. For config, an empty search value is treated as `is set`.  Filters apply to prompt versions before aggregation: returned versions, labels, and lastConfig reflect only matching versions.  Example: [{\"type\":\"string\",\"column\":\"name\",\"operator\":\"starts with\",\"value\":\"tools/\"},{\"type\":\"string\",\"column\":\"name\",\"operator\":\"ends with\",\"value\":\"/description\"}] |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
prompts_list().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::PromptMetaListResponse**](PromptMetaListResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## prompts_list_v3

> models::PromptMetaListV3Response prompts_list_v3(name, label, tag, version, cursor, limit, from_updated_at, to_updated_at, filter, options)


Get a list of prompts with their latest version, production version and shared tags.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**name** | Option<**String**> |  |  |
**label** | Option<**String**> |  |  |
**tag** | Option<**String**> |  |  |
**version** | Option<**i64**> | Only include prompts that have this version number. |  |
**cursor** | Option<**String**> | cursor from the previous response's meta.cursor, omit for the first page |  |
**limit** | Option<**i64**> | limit of items per page, between 1 and 100. Defaults to 10. |  |
**from_updated_at** | Option<**jiff::Timestamp**> | Optional filter to only include prompt versions created/updated on or after a certain datetime (ISO 8601) |  |
**to_updated_at** | Option<**jiff::Timestamp**> | Optional filter to only include prompt versions created/updated before a certain datetime (ISO 8601) |  |
**filter** | Option<**String**> | JSON string containing an array of filter conditions, combined with AND. When provided, this takes precedence over name, version, label, tag, fromUpdatedAt, and toUpdatedAt. An empty array applies no filters. Project scoping and pagination always apply.  Each condition requires `type`, `column`, `operator`, and `value`. Supported types and columns: - `string`: `id`, `name`, `type`. Operators: `=`, `contains`, `does not contain`, `starts with`, `ends with`, `is not empty`. - `stringOptions`: `id`, `name`, `type`. Operators: `any of`, `none of`. Value: non-empty string array. - `number`: `version`. Operators: `=`, `>`, `<`, `>=`, `<=`. Value: number. - `datetime`: `createdAt`, `updatedAt`. Operators: `>`, `<`, `>=`, `<=`. Value: ISO 8601 timestamp. - `arrayOptions`: `labels`, `tags`. Operators: `any of`, `all of`, `none of`. Value: non-empty string array. - `stringObject`: `config`. Requires an additional `key` field. Operators: `=`, `contains`, `does not contain`, `starts with`, `ends with`, `is set`, `is not set`. Value: string (use an empty string for key-presence operators).  String equality is case-sensitive. String search operators use case-insensitive SQL pattern matching: `%` matches any sequence and `_` matches a single character. A backslash escapes these characters; JSON-escape the backslash in the filter value. Asterisks are literal. For config, an empty search value is treated as `is set`.  Filters select prompts with at least one matching version. The returned fields always describe each prompt's latest and production version, whether or not those versions match.  Example: [{\"type\":\"string\",\"column\":\"name\",\"operator\":\"starts with\",\"value\":\"tools/\"},{\"type\":\"string\",\"column\":\"name\",\"operator\":\"ends with\",\"value\":\"/description\"}] |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
prompts_list_v3().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::PromptMetaListV3Response**](PromptMetaListV3Response.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

