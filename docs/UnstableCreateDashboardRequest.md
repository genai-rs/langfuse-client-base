# UnstableCreateDashboardRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **String** |  | 
**description** | Option<**String**> |  | [optional]
**definition** | Option<[**models::UnstableDashboardDefinition**](UnstableDashboardDefinition.md)> |  | [optional]
**filters** | Option<[**Vec<models::UnstableDashboardWidgetFilter>**](UnstableDashboardWidgetFilter.md)> |  | [optional]
**default_date_range** | Option<**String**> | The time range the dashboard opens on when its URL has no `dateRange`: a rolling preset (`5m`, `30m`, `1h`, `3h`, `1d`, `7d`, `30d`, `90d`, `1y`) or a fixed `<fromMs>-<toMs>` in Unix milliseconds. | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


