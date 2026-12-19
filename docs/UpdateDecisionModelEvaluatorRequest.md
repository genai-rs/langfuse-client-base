# UpdateDecisionModelEvaluatorRequest

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | Option<**String**> | New human-readable evaluator name. | [optional]
**description** | Option<**String**> | New description. Set to `null` to clear it. | [optional]
**r#type** | **String** | Evaluator type. The type of an existing evaluator cannot change. | 
**questions** | [**Vec<models::DecisionModelQuestion>**](DecisionModelQuestion.md) | Complete replacement list of typed questions. | 
**model_config** | [**models::EvaluatorModelConfig**](EvaluatorModelConfig.md) |  | 
**variable_mapping** | [**Vec<models::PromptVariableMappingInput>**](PromptVariableMappingInput.md) | Complete replacement mapping from observation or trace data to state keys. | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


