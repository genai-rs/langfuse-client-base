# \UnstableTopicsApi

All URIs are relative to *http://localhost*

Method | HTTP request | Description
------------- | ------------- | -------------
[**unstable_topics_create_facet**](UnstableTopicsApi.md#unstable_topics_create_facet) | **POST** /api/public/unstable/topic-facets | 
[**unstable_topics_create_map**](UnstableTopicsApi.md#unstable_topics_create_map) | **POST** /api/public/unstable/topic-maps | 
[**unstable_topics_delete_map**](UnstableTopicsApi.md#unstable_topics_delete_map) | **DELETE** /api/public/unstable/topic-maps/{mapId} | 
[**unstable_topics_get**](UnstableTopicsApi.md#unstable_topics_get) | **GET** /api/public/unstable/topics/{topicStableId} | 
[**unstable_topics_get_facet**](UnstableTopicsApi.md#unstable_topics_get_facet) | **GET** /api/public/unstable/topic-facets/{facetId} | 
[**unstable_topics_get_map**](UnstableTopicsApi.md#unstable_topics_get_map) | **GET** /api/public/unstable/topic-maps/{mapId} | 
[**unstable_topics_list**](UnstableTopicsApi.md#unstable_topics_list) | **GET** /api/public/unstable/topics | 
[**unstable_topics_list_assignments**](UnstableTopicsApi.md#unstable_topics_list_assignments) | **GET** /api/public/unstable/topic-assignments | 
[**unstable_topics_list_facets**](UnstableTopicsApi.md#unstable_topics_list_facets) | **GET** /api/public/unstable/topic-facets | 
[**unstable_topics_list_maps**](UnstableTopicsApi.md#unstable_topics_list_maps) | **GET** /api/public/unstable/topic-maps | 
[**unstable_topics_list_summaries**](UnstableTopicsApi.md#unstable_topics_list_summaries) | **GET** /api/public/unstable/topic-summaries | 
[**unstable_topics_preview_map**](UnstableTopicsApi.md#unstable_topics_preview_map) | **POST** /api/public/unstable/topic-map-previews | 
[**unstable_topics_refresh_map**](UnstableTopicsApi.md#unstable_topics_refresh_map) | **POST** /api/public/unstable/topic-maps/{mapId}/refresh | 
[**unstable_topics_update_facet**](UnstableTopicsApi.md#unstable_topics_update_facet) | **PATCH** /api/public/unstable/topic-facets/{facetId} | 
[**unstable_topics_update_map**](UnstableTopicsApi.md#unstable_topics_update_map) | **PATCH** /api/public/unstable/topic-maps/{mapId} | 



## unstable_topics_create_facet

> models::UnstableTopicFacetDetail unstable_topics_create_facet(unstable_create_topic_facet_request, options)


Unstable: Topics is in public beta. The shape may change without notice.  Create a custom facet without attaching it to a live map or processing traces. To find unattached facets in the list, pass `active=false`. Requires `topics:read` and `topics:CUD` in a configured Topics project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**unstable_create_topic_facet_request** | [**UnstableCreateTopicFacetRequest**](UnstableCreateTopicFacetRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_create_facet().configuration(&configuration).unstable_create_topic_facet_request(..).options(&options).call().await
```

### Return type

[**models::UnstableTopicFacetDetail**](UnstableTopicFacetDetail.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_create_map

> models::UnstableTopicMapDetail unstable_topics_create_map(unstable_create_topic_map_request, options)


Unstable: Topics is in public beta. The shape may change without notice.  Create a live map for future traces without backfilling, or a one-off snapshot over a fixed window. Live maps follow the latest facet versions; snapshots pin saved versions and reuse summaries by default. Processing traces and naming topics may incur model charges. Requires Topics setup. Do not mix live and snapshot fields. Requires `topics:read` and `topics:CUD`. A project-wide pause allows snapshots without resuming automatic intake. A provider block rejects snapshots with 409 `conflict`.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**unstable_create_topic_map_request** | [**UnstableCreateTopicMapRequest**](UnstableCreateTopicMapRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_create_map().configuration(&configuration).unstable_create_topic_map_request(..).options(&options).call().await
```

### Return type

[**models::UnstableTopicMapDetail**](UnstableTopicMapDetail.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_delete_map

> models::UnstableDeleteTopicMapResponse unstable_topics_delete_map(map_id, unstable_delete_topic_map_request, options)


Unstable: Topics is in public beta. The shape may change without notice.  Delete a live map or snapshot and its runs. Shared summaries, source traces and past charges are unaffected. Returns 409 if the map is busy, the snapshot queue state cannot be verified, or `ifRevision` is stale. Requires `topics:read` and `topics:CUD`.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**map_id** | **String** |  | [required] |
**unstable_delete_topic_map_request** | [**UnstableDeleteTopicMapRequest**](UnstableDeleteTopicMapRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_delete_map().configuration(&configuration).map_id(..).unstable_delete_topic_map_request(..).options(&options).call().await
```

### Return type

[**models::UnstableDeleteTopicMapResponse**](UnstableDeleteTopicMapResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_get

> models::UnstableTopicWithStatus unstable_topics_get(topic_stable_id, from_timestamp, to_timestamp, map_id, map_name, map_kind, options)


Unstable: Topics is in public beta. The shape may change without notice.  Get one topic by its stable id. Retired topics are not found. When no map filter is passed, searches live maps first and falls back to snapshots.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**topic_stable_id** | **String** |  | [required] |
**from_timestamp** | Option<**jiff::Timestamp**> | Start of the window used for `traceCount`. Defaults to 7 days before `toTimestamp` for live maps, or the snapshot's fixed window. |  |
**to_timestamp** | Option<**jiff::Timestamp**> | End of the window used for `traceCount`. Defaults to now for live maps, or the snapshot's fixed window. |  |
**map_id** | Option<**String**> | Scope to a specific topic map (`live_<id>` or `snapshot_<id>`). |  |
**map_name** | Option<**String**> | Scope by map name (case-insensitive). |  |
**map_kind** | Option<[**UnstableTopicMapKind**](UnstableTopicMapKind.md)> | Scope by map kind (`live` or `snapshot`). |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_get().configuration(&configuration).topic_stable_id(..).options(&options).call().await
```

### Return type

[**models::UnstableTopicWithStatus**](UnstableTopicWithStatus.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_get_facet

> models::UnstableTopicFacetDetail unstable_topics_get_facet(facet_id, options)


Unstable: Topics is in public beta. The shape may change without notice.  Get one Topics facet by id, including inactive facets. Check `liveMapIds` before editing and pass `revision` as `ifRevision` to update it. Requires `topics:read` in the selected project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**facet_id** | **String** |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_get_facet().configuration(&configuration).facet_id(..).options(&options).call().await
```

### Return type

[**models::UnstableTopicFacetDetail**](UnstableTopicFacetDetail.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_get_map

> models::UnstableTopicMapDetail unstable_topics_get_map(map_id, refresh_request_id, options)


Unstable: Topics is in public beta. The shape may change without notice.  Get one topic map by id (`live_<id>` for a live map or `snapshot_<id>` for a snapshot). Use its `revision` for edits or deletion. Live maps also report manual refresh availability. Poll snapshot detail for the latest status, including interrupted jobs reported as `failed`. Requires `topics:read` in the selected project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**map_id** | **String** |  | [required] |
**refresh_request_id** | Option<**String**> | Report attempts for a manual refresh accepted on this map with the same API key within 24 hours. Unknown requests return 404. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_get_map().configuration(&configuration).map_id(..).options(&options).call().await
```

### Return type

[**models::UnstableTopicMapDetail**](UnstableTopicMapDetail.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_list

> models::UnstableTopicList unstable_topics_list(from_timestamp, to_timestamp, map_id, map_name, map_kind, facet_id, facet_name, filter, order_by, page, limit, options)


Unstable: Topics is in public beta. The shape may change without notice.  List the topics of each matched map's current serving runs, with the number of traces currently assigned to each topic in the window. Retired topics are not listed. `facets` holds per-(map, facet) trace counts by topic status.  When no map filter (`mapId`, `mapName`, `mapKind`) is passed, defaults to all live maps only. `mapName` searches both live maps and snapshots and returns results for all matching maps. `mapName` and `mapKind` match at most the newest 100 snapshots; pass `mapId` for older ones.  The window applies to the trace start time. It defaults to the last 7 days for live maps (at most 30 days) or each snapshot's fixed window when querying snapshots. When matched maps use different windows and no explicit timestamps are passed, top-level `window` is `null` and each entry in `facets` carries its own `window`.  Top-level query parameters (`mapId`, `mapName`, `mapKind`, `facetId`, `facetName`) are ANDed with `filter`. `filter` is a JSON array of filter conditions combined with AND. String matching is case-insensitive. Columns: `mapId` (stringOptions), `mapKind` (stringOptions), `mapName` (string, stringOptions), `facetId` (stringOptions), `facetName` (string, stringOptions), `stableId` (stringOptions), `name` (string, stringOptions).

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**from_timestamp** | Option<**jiff::Timestamp**> | Start of the window (trace start time, inclusive). Defaults to 7 days before `toTimestamp` for live maps, or the snapshot's fixed window. |  |
**to_timestamp** | Option<**jiff::Timestamp**> | End of the window (trace start time, exclusive). Defaults to now for live maps, or the snapshot's fixed window. |  |
**map_id** | Option<**String**> | Scope to a specific topic map (`live_<id>` or `snapshot_<id>`). |  |
**map_name** | Option<**String**> | Scope by map name (case-insensitive). Searches both live maps and snapshots. |  |
**map_kind** | Option<[**UnstableTopicMapKind**](UnstableTopicMapKind.md)> | Scope by map kind (`live` or `snapshot`). |  |
**facet_id** | Option<**String**> | Filter to a specific facet id. |  |
**facet_name** | Option<**String**> | Filter by facet name (case-insensitive). |  |
**filter** | Option<**String**> | JSON array of filter conditions, for example `[{\"type\":\"stringOptions\",\"column\":\"facetName\",\"operator\":\"any of\",\"value\":[\"Issues\"]}]`. |  |
**order_by** | Option<[**UnstableTopicsOrderBy**](UnstableTopicsOrderBy.md)> | Defaults to `traceCount.desc`. |  |
**page** | Option<**i64**> | 1-based page number. Defaults to `1`. |  |
**limit** | Option<**i64**> | Maximum number of items per page. Defaults to `50`, at most `100`. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_list().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::UnstableTopicList**](UnstableTopicList.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_list_assignments

> models::UnstableTopicAssignmentList unstable_topics_list_assignments(from_timestamp, to_timestamp, map_id, map_name, map_kind, facet_id, facet_name, topic_stable_id, topic_name, trace_id, status, filter, order_by, limit, cursor, options)


Unstable: Topics is in public beta. The shape may change without notice.  List the current topic assignment per trace, facet, and map: `assigned` with its topic, or `outlier` when no topic fits. Defaults to all live maps unless `mapId`, `mapName`, or `mapKind` targets a snapshot. Summarized traces that are not assigned yet are not listed; find them through `GET /topic-summaries` with `assignmentStatus`.  The window applies to the trace start time. It defaults to the last 7 days for live maps (at most 30 days, floored by the plan's data access window) or each snapshot's fixed window when querying snapshots. Without `fromTimestamp` and `toTimestamp`, a `traceId` filter reads the listed traces at their own start time within the last 93 days. Without timestamps, matched maps must share one window; maps with different windows (for example several snapshots) return 400 `invalid_query` with the candidate `mapId`s. `mapName` and `mapKind` match at most the newest 100 snapshots; pass `mapId` for older ones.  Each request scans a bounded number of candidate rows. A page shorter than `limit` (even an empty one) with a `meta.cursor` does not indicate completion; continue with the cursor until it is null.  Top-level query parameters (`mapId`, `mapName`, `mapKind`, `facetId`, `facetName`, `topicStableId`, `topicName`, `traceId`, `status`) are ANDed with `filter`. `filter` is a JSON array of filter conditions combined with AND, with at most 100 `traceId` values. Columns: `traceId`, `mapId`, `mapKind`, `mapName`, `facetId`, `facetName`, `environment`, `topicStableId`, `topicName` (stringOptions; `mapName` also supports string), `status` (stringOptions, `any of` only: `assigned`, `outlier`), `timestamp`, `createdAt` (datetime).

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**from_timestamp** | Option<**jiff::Timestamp**> | Start of the window (trace start time, inclusive). Defaults to 7 days before `toTimestamp` for live maps, or the snapshot's fixed window. |  |
**to_timestamp** | Option<**jiff::Timestamp**> | End of the window (trace start time, exclusive). Defaults to now for live maps, or the snapshot's fixed window. |  |
**map_id** | Option<**String**> | Scope to a specific topic map (`live_<id>` or `snapshot_<id>`). |  |
**map_name** | Option<**String**> | Scope by map name (case-insensitive). Searches both live maps and snapshots. |  |
**map_kind** | Option<[**UnstableTopicMapKind**](UnstableTopicMapKind.md)> | Scope by map kind (`live` or `snapshot`). |  |
**facet_id** | Option<**String**> | Filter to a specific facet id. |  |
**facet_name** | Option<**String**> | Filter by facet name (case-insensitive). |  |
**topic_stable_id** | Option<**String**> | Filter to a specific topic stable id. |  |
**topic_name** | Option<**String**> | Filter by topic name (case-insensitive). |  |
**trace_id** | Option<**String**> | Filter to a specific trace id. |  |
**status** | Option<**String**> | Filter by assignment status (`assigned` or `outlier`). |  |
**filter** | Option<**String**> | JSON array of filter conditions, for example `[{\"type\":\"stringOptions\",\"column\":\"topicName\",\"operator\":\"any of\",\"value\":[\"Refunds\"]}]`. |  |
**order_by** | Option<[**UnstableTopicResultsOrderBy**](UnstableTopicResultsOrderBy.md)> | Defaults to `timestamp.desc`. |  |
**limit** | Option<**i64**> | Maximum number of rows per page. Defaults to `50`, at most `100`. |  |
**cursor** | Option<**String**> | The `meta.cursor` of the previous page. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_list_assignments().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::UnstableTopicAssignmentList**](UnstableTopicAssignmentList.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_list_facets

> models::UnstableTopicFacetList unstable_topics_list_facets(name, active, filter, page, limit, options)


Unstable: Topics is in public beta. The shape may change without notice.  List the project's Topics facets. Only active facets (included in a live map) are returned unless `active` is passed or `filter` contains an `active` condition.  Top-level query parameters (`name`, `active`) are ANDed with `filter`. `filter` is a JSON array of filter conditions combined with AND. String matching is case-insensitive. Columns: `id` (stringOptions), `name` (string, stringOptions), `description` (string), `isBuiltIn` (boolean), `active` (boolean).

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**name** | Option<**String**> | Filter by facet name (case-insensitive). |  |
**active** | Option<**bool**> | Filter by whether the facet is active in at least one live map. |  |
**filter** | Option<**String**> | JSON array of filter conditions, for example `[{\"type\":\"string\",\"column\":\"name\",\"operator\":\"contains\",\"value\":\"issue\"}]`. |  |
**page** | Option<**i64**> | 1-based page number. Defaults to `1`. |  |
**limit** | Option<**i64**> | Maximum number of items per page. Defaults to `50`, at most `100`. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_list_facets().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::UnstableTopicFacetList**](UnstableTopicFacetList.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_list_maps

> models::UnstableTopicMapList unstable_topics_list_maps(kind, name, enabled, status, filter, page, limit, options)


Unstable: Topics is in public beta. The shape may change without notice.  List the project's topic maps: both continuous live maps (`live_<id>`) and one-off snapshot analyses (`snapshot_<id>`). Each map selects traces with a filter and clusters them across its configured facets.  Top-level query parameters (`kind`, `name`, `enabled`, `status`) are ANDed with `filter`. `filter` is a JSON array of filter conditions combined with AND. String matching is case-insensitive. Columns: `id` (stringOptions), `kind` (stringOptions), `name` (string, stringOptions), `enabled` (boolean), `status` (stringOptions).

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**kind** | Option<[**UnstableTopicMapKind**](UnstableTopicMapKind.md)> | Filter by map kind (`live` or `snapshot`). |  |
**name** | Option<**String**> | Filter by map name (case-insensitive). |  |
**enabled** | Option<**bool**> | Filter live maps by whether automatic processing is enabled. |  |
**status** | Option<**String**> | Filter snapshots by execution status (`queued`, `running`, `completed`, `completed_with_errors`, `failed`). |  |
**filter** | Option<**String**> | JSON array of filter conditions, for example `[{\"type\":\"string\",\"column\":\"name\",\"operator\":\"contains\",\"value\":\"support\"}]`. |  |
**page** | Option<**i64**> | 1-based page number. Defaults to `1`. |  |
**limit** | Option<**i64**> | Maximum number of items per page. Defaults to `50`, at most `100`. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_list_maps().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::UnstableTopicMapList**](UnstableTopicMapList.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_list_summaries

> models::UnstableTopicSummaryList unstable_topics_list_summaries(from_timestamp, to_timestamp, map_id, map_name, map_kind, facet_id, facet_name, topic_stable_id, topic_name, trace_id, state, assignment_status, filter, truncate_summaries, order_by, limit, cursor, options)


Unstable: Topics is in public beta. The shape may change without notice.  List the current Topics summary per trace and facet: what the trace is about from the facet's perspective. A trace that was re-summarized lists only its latest summary.  The window applies to the trace start time. It defaults to the last 7 days for live maps (at most 30 days, floored by the plan's data access window) or each snapshot's fixed window when querying snapshots. Without `fromTimestamp` and `toTimestamp`, a `traceId` filter reads the listed traces at their own start time within the last 93 days. Without timestamps, matched maps must share one window; maps with different windows (for example several snapshots) return 400 `invalid_query` with the candidate `mapId`s. `mapName` and `mapKind` match at most the newest 100 snapshots; pass `mapId` for older ones.  Each request scans a bounded number of candidate rows. A page shorter than `limit` (even an empty one) with a `meta.cursor` does not indicate completion; continue with the cursor until it is null.  Top-level query parameters (`mapId`, `mapName`, `mapKind`, `facetId`, `facetName`, `topicStableId`, `topicName`, `traceId`, `state`, `assignmentStatus`) are ANDed with `filter`. `filter` is a JSON array of filter conditions combined with AND, with at most 100 `traceId` values. Columns: `traceId`, `mapId`, `mapKind`, `mapName`, `facetId`, `facetName`, `environment` (stringOptions; `mapName` also supports string), `timestamp`, `createdAt` (datetime), `state`, `topicStableId`, `topicName` (stringOptions), `assignmentStatus` (stringOptions, `any of` only).

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**from_timestamp** | Option<**jiff::Timestamp**> | Start of the window (trace start time, inclusive). Defaults to 7 days before `toTimestamp` for live maps, or the snapshot's fixed window. |  |
**to_timestamp** | Option<**jiff::Timestamp**> | End of the window (trace start time, exclusive). Defaults to now for live maps, or the snapshot's fixed window. |  |
**map_id** | Option<**String**> | Scope to a specific topic map (`live_<id>` or `snapshot_<id>`). |  |
**map_name** | Option<**String**> | Scope by map name (case-insensitive). Searches both live maps and snapshots. |  |
**map_kind** | Option<[**UnstableTopicMapKind**](UnstableTopicMapKind.md)> | Scope by map kind (`live` or `snapshot`). |  |
**facet_id** | Option<**String**> | Filter to a specific facet id. |  |
**facet_name** | Option<**String**> | Filter by facet name (case-insensitive). |  |
**topic_stable_id** | Option<**String**> | Filter to a specific topic stable id. |  |
**topic_name** | Option<**String**> | Filter by topic name (case-insensitive). |  |
**trace_id** | Option<**String**> | Filter to a specific trace id. |  |
**state** | Option<**String**> | Filter by summary state (`complete`, `not_applicable`, `insufficient_input`, `empty_input`, `input_too_large`). |  |
**assignment_status** | Option<**String**> | Filter by assignment status (`assigned`, `outlier`, `awaiting_map`). |  |
**filter** | Option<**String**> | JSON array of filter conditions, for example `[{\"type\":\"stringOptions\",\"column\":\"traceId\",\"operator\":\"any of\",\"value\":[\"<trace id>\"]}]`. |  |
**truncate_summaries** | Option<**bool**> | Whether to truncate summaries to 500 characters. Defaults to `false`. |  |
**order_by** | Option<[**UnstableTopicResultsOrderBy**](UnstableTopicResultsOrderBy.md)> | Defaults to `timestamp.desc`. |  |
**limit** | Option<**i64**> | Maximum number of rows per page. Defaults to `50`, at most `100`. |  |
**cursor** | Option<**String**> | The `meta.cursor` of the previous page. |  |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_list_summaries().configuration(&configuration).options(&options).call().await
```

### Return type

[**models::UnstableTopicSummaryList**](UnstableTopicSummaryList.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_preview_map

> models::UnstablePreviewTopicMapResponse unstable_topics_preview_map(unstable_preview_topic_map_request, options)


Unstable: Topics is in public beta. The shape may change without notice.  Estimate matching and sampled trace counts without saving a map or calling a model. Set `sampleLimit` to return real sampled trace references. Supply saved facet versions to estimate how many sampled traces already have a reusable summary. Totals and coverage are estimates. A preview does not reserve traces or change which traces a map processes. If the query exceeds resource limits, narrow the time window or add filters and retry. Requires `topics:read`, `traces:read` and a configured Topics project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**unstable_preview_topic_map_request** | [**UnstablePreviewTopicMapRequest**](UnstablePreviewTopicMapRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_preview_map().configuration(&configuration).unstable_preview_topic_map_request(..).options(&options).call().await
```

### Return type

[**models::UnstablePreviewTopicMapResponse**](UnstablePreviewTopicMapResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_refresh_map

> models::UnstableRefreshTopicMapResponse unstable_topics_refresh_map(map_id, unstable_refresh_topic_map_request, options)


Unstable: Topics is in public beta. The shape may change without notice.  Start a new clustering run for each facet of a live map using existing summaries and embeddings. Naming topics may incur model charges. A 202 response means accepted, not published. Poll the map for serving run ids. Returns 409 if busy or 429 during the 15-minute refresh cooldown. Requires `topics:read` and `topics:CUD`. An enabled map may be refreshed while project-wide processing is paused, unless the provider is blocked.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**map_id** | **String** |  | [required] |
**unstable_refresh_topic_map_request** | [**UnstableRefreshTopicMapRequest**](UnstableRefreshTopicMapRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_refresh_map().configuration(&configuration).map_id(..).unstable_refresh_topic_map_request(..).options(&options).call().await
```

### Return type

[**models::UnstableRefreshTopicMapResponse**](UnstableRefreshTopicMapResponse.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_update_facet

> models::UnstableTopicFacetDetail unstable_topics_update_facet(facet_id, unstable_update_topic_facet_request, options)


Unstable: Topics is in public beta. The shape may change without notice.  Change a facet's prompt, label definition or output configuration. Prompt and label changes create a new version for future traces on every connected live map, without backfill. Snapshots keep their pinned versions. Clustering and display settings do not create a version. Built-in definitions cannot be edited. A stale `ifRevision` returns 409. Requires `topics:read` and `topics:CUD` in a configured Topics project.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**facet_id** | **String** |  | [required] |
**unstable_update_topic_facet_request** | [**UnstableUpdateTopicFacetRequest**](UnstableUpdateTopicFacetRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_update_facet().configuration(&configuration).facet_id(..).unstable_update_topic_facet_request(..).options(&options).call().await
```

### Return type

[**models::UnstableTopicFacetDetail**](UnstableTopicFacetDetail.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


## unstable_topics_update_map

> models::UnstableTopicMapDetail unstable_topics_update_map(map_id, unstable_update_topic_map_request, options)


Unstable: Topics is in public beta. The shape may change without notice.  Update a live map. Omitted fields stay unchanged; supplied lists replace the entire list. Disabling the map retains its results. A stale `ifRevision` returns 409. Snapshots cannot be edited. Requires `topics:read` and `topics:CUD`.

### Parameters

Name | Type | Description  | Required | Notes
------------- | ------------- | ------------- | ------------- | -------------
**map_id** | **String** |  | [required] |
**unstable_update_topic_map_request** | [**UnstableUpdateTopicMapRequest**](UnstableUpdateTopicMapRequest.md) |  | [required] |
**options** | Option<&timvw_rust_runtime::RequestOptions> | Per-call extra headers, query parameters and base URL, applied after everything else ([`RequestOptions`](https://docs.rs/timvw-rust-runtime/latest/timvw_rust_runtime/struct.RequestOptions.html)) |  |

```rust,ignore
unstable_topics_update_map().configuration(&configuration).map_id(..).unstable_update_topic_map_request(..).options(&options).call().await
```

### Return type

[**models::UnstableTopicMapDetail**](UnstableTopicMapDetail.md)

### Authorization

[BasicAuth](../README.md#BasicAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

