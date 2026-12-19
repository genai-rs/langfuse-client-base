# UnstableTopicMapRefresh

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**running** | **bool** |  | 
**runs** | Option<[**Vec<models::UnstableTopicMapRefreshAttempt>**](UnstableTopicMapRefreshAttempt.md)> | Returned when polling with `refreshRequestId`. Attempts are independent of the published run serving each facet. | [optional]
**available_at** | Option<**jiff::Timestamp**> | When the refresh cooldown ends, or null if there is no cooldown. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


