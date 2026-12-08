# \EvaluationRulesApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**evaluation_rules_create**](EvaluationRulesApi.md#evaluation_rules_create) | **POST** /api/public/v2/evaluation-rules | 
[**evaluation_rules_delete**](EvaluationRulesApi.md#evaluation_rules_delete) | **DELETE** /api/public/v2/evaluation-rules/{evaluationRuleId} | 
[**evaluation_rules_get**](EvaluationRulesApi.md#evaluation_rules_get) | **GET** /api/public/v2/evaluation-rules/{evaluationRuleId} | 
[**evaluation_rules_list**](EvaluationRulesApi.md#evaluation_rules_list) | **GET** /api/public/v2/evaluation-rules | 
[**evaluation_rules_update**](EvaluationRulesApi.md#evaluation_rules_update) | **PATCH** /api/public/v2/evaluation-rules/{evaluationRuleId} | 



## evaluation_rules_create

> models::EvaluationRule evaluation_rules_create(create_evaluation_rule_request, options)


Create an evaluation rule using stable evaluator identifiers.  An evaluation rule defines **which** incoming observations or traces should be evaluated and how prompt variables should be populated.  Key behavior: - rule names are not identifiers and do not need to be unique - rules always use the latest version of each associated evaluator - an enabled rule requires at least one evaluator assignment - omit `target` to create an observation rule; set `target=trace` to evaluate the messages of whole traces. The target cannot be changed later. - omit `sampling` to evaluate every matching observation, or every matching trace for trace rules - omit `filter` to match every incoming observation, or every trace for trace rules - `datasetId` is the public filter name for selecting experiment datasets on observation rules  Trace rules accept only the trace filter columns and operators listed on `EvaluationRuleFilter`. Every `llm_as_judge` and `decision_model` assignment must read only `threads`, from the evaluator's default mapping or a rule-specific `variableMapping`; Langfuse does not fill one in. Observation rules reject `threads` mappings. Both are rejected with `400`.  Deployments that run `LANGFUSE_MIGRATION_V4_WRITE_MODE=legacy` do not write the events table that trace rules read, so creating a trace rule there returns `403`.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**create_evaluation_rule_request** | [**CreateEvaluationRuleRequest**](CreateEvaluationRuleRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
evaluation_rules_create().configuration(&configuration).create_evaluation_rule_request(..).options(&options).call().await
```

### Return type

[**models::EvaluationRule**](EvaluationRule.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## evaluation_rules_delete

> models::DeletedEvaluationRule evaluation_rules_delete(evaluation_rule_id, options)


Delete an evaluation rule.  This removes the live-ingestion rule only. It does not delete associated evaluators or scores already produced by them.  Legacy rules can also be deleted. Their evaluators and previously produced scores are preserved.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**evaluation_rule_id** | **String** | Stable evaluation-rule identifier returned by the evaluation-rule endpoints. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
evaluation_rules_delete().configuration(&configuration).evaluation_rule_id(..).options(&options).call().await
```

### Return type

[**models::DeletedEvaluationRule**](DeletedEvaluationRule.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## evaluation_rules_get

> models::EvaluationRule evaluation_rules_get(evaluation_rule_id, options)


Get one evaluation rule, including a legacy rule, by its stable identifier.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**evaluation_rule_id** | **String** | Stable evaluation-rule identifier returned by the evaluation-rule endpoints. | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
evaluation_rules_get().configuration(&configuration).evaluation_rule_id(..).options(&options).call().await
```

### Return type

[**models::EvaluationRule**](EvaluationRule.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## evaluation_rules_list

> models::EvaluationRulesPage evaluation_rules_list(limit, cursor, target, options)


List evaluation rules in newest-first creation order.  This includes legacy rules, so they can be inspected and migrated. Use `target` to list one kind of rule. Treat the cursor as opaque and return it unchanged.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**limit** | Option<**i64**> | Maximum number of items to return. Defaults to `50` and cannot exceed `100`. |  |
**cursor** | Option<**String**> | Opaque cursor returned by the previous page. |  |
**target** | Option<**String**> | Return only rules with this `target`: `observation`, `trace`, `legacy_trace`, or `legacy_dataset`. Any other value is rejected with `400`. Omit to list every rule. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
evaluation_rules_list().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::EvaluationRulesPage**](EvaluationRulesPage.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## evaluation_rules_update

> models::EvaluationRule evaluation_rules_update(evaluation_rule_id, update_evaluation_rule_request, options)


Update an evaluation rule by its stable identifier.  Provide only the fields to change. Providing `evaluatorAssignments` replaces the complete assignment list. Replacing the list with an empty array disables the rule. Setting `enabled=true` is rejected when the resulting assignment list is empty, including when both fields are sent in the same request.  A rule's `target` cannot be changed. Trace rules accept trace filter columns and only `threads` variable mappings; observation rules reject `threads` mappings. Both are rejected with `400`.  Legacy rules follow the existing lifecycle restrictions: they can be deactivated with `enabled=false`, but their name, filters, sampling, and evaluator assignments cannot be changed.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**evaluation_rule_id** | **String** | Stable evaluation-rule identifier returned by the evaluation-rule endpoints. | [required] |
**update_evaluation_rule_request** | [**UpdateEvaluationRuleRequest**](UpdateEvaluationRuleRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
evaluation_rules_update().configuration(&configuration).evaluation_rule_id(..).update_evaluation_rule_request(..).options(&options).call().await
```

### Return type

[**models::EvaluationRule**](EvaluationRule.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

