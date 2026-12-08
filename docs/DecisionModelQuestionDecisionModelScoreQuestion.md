# DecisionModelQuestionDecisionModelScoreQuestion

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** | Question identifier. Must be unique within the evaluator. | 
**score_name** | **String** | Name of the score this question produces. Must be unique within the evaluator. | 
**instructions** | [**models::DecisionModelEntry**](DecisionModelEntry.md) |  | 
**criteria** | [**Vec<models::DecisionModelScoreCriterion>**](DecisionModelScoreCriterion.md) | The levels of the scale. Between 2 and 10, ordered from lowest to highest. | 
**r#type** | **Type** |  (enum: score) | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


