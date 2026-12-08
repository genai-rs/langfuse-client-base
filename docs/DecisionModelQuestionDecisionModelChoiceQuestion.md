# DecisionModelQuestionDecisionModelChoiceQuestion

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** | Question identifier. Must be unique within the evaluator. | 
**score_name** | **String** | Name of the score this question produces. Must be unique within the evaluator. | 
**instructions** | [**models::DecisionModelEntry**](DecisionModelEntry.md) |  | 
**criteria** | [**Vec<models::DecisionModelChoiceCriterion>**](DecisionModelChoiceCriterion.md) | The allowed answers. Between 2 and 255, with unique values. | 
**r#type** | **Type** |  (enum: choice) | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


