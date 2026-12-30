# UnstableDashboard

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  | 
**created_at** | **jiff::Timestamp** |  | 
**updated_at** | **jiff::Timestamp** |  | 
**name** | **String** |  | 
**description** | **String** |  | 
**definition** | [**models::UnstableDashboardDefinition**](UnstableDashboardDefinition.md) |  | 
**filters** | [**Vec<models::UnstableDashboardWidgetFilter>**](UnstableDashboardWidgetFilter.md) | Dashboard-level filters applied to all widgets on the dashboard. | 
**default_date_range** | Option<**String**> | The time range the dashboard opens on when its URL has no `dateRange`. `null` when the dashboard has no saved range. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


