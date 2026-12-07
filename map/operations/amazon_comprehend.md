<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonComprehend — operations

Accessor: `client.amazon_comprehend` · Source: `amazon_comprehend/apis/amazon_comprehend.py` · 84 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_comprehend.batch_detect_dominant_language

- **Route**: `POST /#BatchDetectDominantLanguage`
- **Auth**: `sigv4`
- **Signature**: `def batch_detect_dominant_language(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDetectDominantLanguageErrorBody]`
- **Error**: `BatchDetectDominantLanguageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_comprehend/models/enums/x_amz_target.py` |
| `BatchDetectDominantLanguageErrorBody` | `amazon_comprehend/errors/batch_detect_dominant_language_error.py` |

### client.amazon_comprehend.batch_detect_entities

- **Route**: `POST /#BatchDetectEntities`
- **Auth**: `sigv4`
- **Signature**: `def batch_detect_entities(x_amz_target: XAmzTargetBatchDetectEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDetectEntitiesErrorBody]`
- **Error**: `BatchDetectEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDetectEntitiesOrStr` | `amazon_comprehend/models/enums/x_amz_target_batch_detect_entities.py` |
| `BatchDetectEntitiesErrorBody` | `amazon_comprehend/errors/batch_detect_entities_error.py` |

### client.amazon_comprehend.batch_detect_key_phrases

- **Route**: `POST /#BatchDetectKeyPhrases`
- **Auth**: `sigv4`
- **Signature**: `def batch_detect_key_phrases(x_amz_target: XAmzTargetBatchDetectKeyPhrasesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDetectKeyPhrasesErrorBody]`
- **Error**: `BatchDetectKeyPhrasesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDetectKeyPhrasesOrStr` | `amazon_comprehend/models/enums/x_amz_target_batch_detect_key_phrases.py` |
| `BatchDetectKeyPhrasesErrorBody` | `amazon_comprehend/errors/batch_detect_key_phrases_error.py` |

### client.amazon_comprehend.batch_detect_sentiment

- **Route**: `POST /#BatchDetectSentiment`
- **Auth**: `sigv4`
- **Signature**: `def batch_detect_sentiment(x_amz_target: XAmzTargetBatchDetectSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDetectSentimentErrorBody]`
- **Error**: `BatchDetectSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDetectSentimentOrStr` | `amazon_comprehend/models/enums/x_amz_target_batch_detect_sentiment.py` |
| `BatchDetectSentimentErrorBody` | `amazon_comprehend/errors/batch_detect_sentiment_error.py` |

### client.amazon_comprehend.batch_detect_syntax

- **Route**: `POST /#BatchDetectSyntax`
- **Auth**: `sigv4`
- **Signature**: `def batch_detect_syntax(x_amz_target: XAmzTargetBatchDetectSyntaxOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDetectSyntaxErrorBody]`
- **Error**: `BatchDetectSyntaxErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDetectSyntaxOrStr` | `amazon_comprehend/models/enums/x_amz_target_batch_detect_syntax.py` |
| `BatchDetectSyntaxErrorBody` | `amazon_comprehend/errors/batch_detect_syntax_error.py` |

### client.amazon_comprehend.batch_detect_targeted_sentiment

- **Route**: `POST /#BatchDetectTargetedSentiment`
- **Auth**: `sigv4`
- **Signature**: `def batch_detect_targeted_sentiment(x_amz_target: XAmzTargetBatchDetectTargetedSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDetectTargetedSentimentErrorBody]`
- **Error**: `BatchDetectTargetedSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDetectTargetedSentimentOrStr` | `amazon_comprehend/models/enums/x_amz_target_batch_detect_targeted_sentiment.py` |
| `BatchDetectTargetedSentimentErrorBody` | `amazon_comprehend/errors/batch_detect_targeted_sentiment_error.py` |

### client.amazon_comprehend.classify_document

- **Route**: `POST /#ClassifyDocument`
- **Auth**: `sigv4`
- **Signature**: `def classify_document(x_amz_target: XAmzTargetClassifyDocumentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ClassifyDocumentErrorBody]`
- **Error**: `ClassifyDocumentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetClassifyDocumentOrStr` | `amazon_comprehend/models/enums/x_amz_target_classify_document.py` |
| `ClassifyDocumentErrorBody` | `amazon_comprehend/errors/classify_document_error.py` |

### client.amazon_comprehend.contains_pii_entities

- **Route**: `POST /#ContainsPiiEntities`
- **Auth**: `sigv4`
- **Signature**: `def contains_pii_entities(x_amz_target: XAmzTargetContainsPiiEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ContainsPiiEntitiesErrorBody]`
- **Error**: `ContainsPiiEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetContainsPiiEntitiesOrStr` | `amazon_comprehend/models/enums/x_amz_target_contains_pii_entities.py` |
| `ContainsPiiEntitiesErrorBody` | `amazon_comprehend/errors/contains_pii_entities_error.py` |

### client.amazon_comprehend.create_dataset

- **Route**: `POST /#CreateDataset`
- **Auth**: `sigv4`
- **Signature**: `def create_dataset(x_amz_target: XAmzTargetCreateDatasetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDatasetErrorBody]`
- **Error**: `CreateDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDatasetOrStr` | `amazon_comprehend/models/enums/x_amz_target_create_dataset.py` |
| `CreateDatasetErrorBody` | `amazon_comprehend/errors/create_dataset_error.py` |

### client.amazon_comprehend.create_document_classifier

- **Route**: `POST /#CreateDocumentClassifier`
- **Auth**: `sigv4`
- **Signature**: `def create_document_classifier(x_amz_target: XAmzTargetCreateDocumentClassifierOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDocumentClassifierErrorBody]`
- **Error**: `CreateDocumentClassifierErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateDocumentClassifierOrStr` | `amazon_comprehend/models/enums/x_amz_target_create_document_classifier.py` |
| `CreateDocumentClassifierErrorBody` | `amazon_comprehend/errors/create_document_classifier_error.py` |

### client.amazon_comprehend.create_endpoint

- **Route**: `POST /#CreateEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def create_endpoint(x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEndpointErrorBody]`
- **Error**: `CreateEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateEndpointOrStr` | `amazon_comprehend/models/enums/x_amz_target_create_endpoint.py` |
| `CreateEndpointErrorBody` | `amazon_comprehend/errors/create_endpoint_error.py` |

### client.amazon_comprehend.create_entity_recognizer

- **Route**: `POST /#CreateEntityRecognizer`
- **Auth**: `sigv4`
- **Signature**: `def create_entity_recognizer(x_amz_target: XAmzTargetCreateEntityRecognizerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEntityRecognizerErrorBody]`
- **Error**: `CreateEntityRecognizerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateEntityRecognizerOrStr` | `amazon_comprehend/models/enums/x_amz_target_create_entity_recognizer.py` |
| `CreateEntityRecognizerErrorBody` | `amazon_comprehend/errors/create_entity_recognizer_error.py` |

### client.amazon_comprehend.create_flywheel

- **Route**: `POST /#CreateFlywheel`
- **Auth**: `sigv4`
- **Signature**: `def create_flywheel(x_amz_target: XAmzTargetCreateFlywheelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateFlywheelErrorBody]`
- **Error**: `CreateFlywheelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateFlywheelOrStr` | `amazon_comprehend/models/enums/x_amz_target_create_flywheel.py` |
| `CreateFlywheelErrorBody` | `amazon_comprehend/errors/create_flywheel_error.py` |

### client.amazon_comprehend.delete_document_classifier

- **Route**: `POST /#DeleteDocumentClassifier`
- **Auth**: `sigv4`
- **Signature**: `def delete_document_classifier(x_amz_target: XAmzTargetDeleteDocumentClassifierOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDocumentClassifierErrorBody]`
- **Error**: `DeleteDocumentClassifierErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDocumentClassifierOrStr` | `amazon_comprehend/models/enums/x_amz_target_delete_document_classifier.py` |
| `DeleteDocumentClassifierErrorBody` | `amazon_comprehend/errors/delete_document_classifier_error.py` |

### client.amazon_comprehend.delete_endpoint

- **Route**: `POST /#DeleteEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def delete_endpoint(x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEndpointErrorBody]`
- **Error**: `DeleteEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEndpointOrStr` | `amazon_comprehend/models/enums/x_amz_target_delete_endpoint.py` |
| `DeleteEndpointErrorBody` | `amazon_comprehend/errors/delete_endpoint_error.py` |

### client.amazon_comprehend.delete_entity_recognizer

- **Route**: `POST /#DeleteEntityRecognizer`
- **Auth**: `sigv4`
- **Signature**: `def delete_entity_recognizer(x_amz_target: XAmzTargetDeleteEntityRecognizerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEntityRecognizerErrorBody]`
- **Error**: `DeleteEntityRecognizerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEntityRecognizerOrStr` | `amazon_comprehend/models/enums/x_amz_target_delete_entity_recognizer.py` |
| `DeleteEntityRecognizerErrorBody` | `amazon_comprehend/errors/delete_entity_recognizer_error.py` |

### client.amazon_comprehend.delete_flywheel

- **Route**: `POST /#DeleteFlywheel`
- **Auth**: `sigv4`
- **Signature**: `def delete_flywheel(x_amz_target: XAmzTargetDeleteFlywheelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFlywheelErrorBody]`
- **Error**: `DeleteFlywheelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFlywheelOrStr` | `amazon_comprehend/models/enums/x_amz_target_delete_flywheel.py` |
| `DeleteFlywheelErrorBody` | `amazon_comprehend/errors/delete_flywheel_error.py` |

### client.amazon_comprehend.delete_resource_policy

- **Route**: `POST /#DeleteResourcePolicy`
- **Auth**: `sigv4`
- **Signature**: `def delete_resource_policy(x_amz_target: XAmzTargetDeleteResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteResourcePolicyErrorBody]`
- **Error**: `DeleteResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteResourcePolicyOrStr` | `amazon_comprehend/models/enums/x_amz_target_delete_resource_policy.py` |
| `DeleteResourcePolicyErrorBody` | `amazon_comprehend/errors/delete_resource_policy_error.py` |

### client.amazon_comprehend.describe_dataset

- **Route**: `POST /#DescribeDataset`
- **Auth**: `sigv4`
- **Signature**: `def describe_dataset(x_amz_target: XAmzTargetDescribeDatasetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDatasetErrorBody]`
- **Error**: `DescribeDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDatasetOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_dataset.py` |
| `DescribeDatasetErrorBody` | `amazon_comprehend/errors/describe_dataset_error.py` |

### client.amazon_comprehend.describe_document_classification_job

- **Route**: `POST /#DescribeDocumentClassificationJob`
- **Auth**: `sigv4`
- **Signature**: `def describe_document_classification_job(x_amz_target: XAmzTargetDescribeDocumentClassificationJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDocumentClassificationJobErrorBody]`
- **Error**: `DescribeDocumentClassificationJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDocumentClassificationJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_document_classification_job.py` |
| `DescribeDocumentClassificationJobErrorBody` | `amazon_comprehend/errors/describe_document_classification_job_error.py` |

### client.amazon_comprehend.describe_document_classifier

- **Route**: `POST /#DescribeDocumentClassifier`
- **Auth**: `sigv4`
- **Signature**: `def describe_document_classifier(x_amz_target: XAmzTargetDescribeDocumentClassifierOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDocumentClassifierErrorBody]`
- **Error**: `DescribeDocumentClassifierErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDocumentClassifierOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_document_classifier.py` |
| `DescribeDocumentClassifierErrorBody` | `amazon_comprehend/errors/describe_document_classifier_error.py` |

### client.amazon_comprehend.describe_dominant_language_detection_job

- **Route**: `POST /#DescribeDominantLanguageDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def describe_dominant_language_detection_job(x_amz_target: XAmzTargetDescribeDominantLanguageDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDominantLanguageDetectionJobErrorBody]`
- **Error**: `DescribeDominantLanguageDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDominantLanguageDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_dominant_language_detection_job.py` |
| `DescribeDominantLanguageDetectionJobErrorBody` | `amazon_comprehend/errors/describe_dominant_language_detection_job_error.py` |

### client.amazon_comprehend.describe_endpoint

- **Route**: `POST /#DescribeEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def describe_endpoint(x_amz_target: XAmzTargetDescribeEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEndpointErrorBody]`
- **Error**: `DescribeEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEndpointOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_endpoint.py` |
| `DescribeEndpointErrorBody` | `amazon_comprehend/errors/describe_endpoint_error.py` |

### client.amazon_comprehend.describe_entities_detection_job

- **Route**: `POST /#DescribeEntitiesDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def describe_entities_detection_job(x_amz_target: XAmzTargetDescribeEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEntitiesDetectionJobErrorBody]`
- **Error**: `DescribeEntitiesDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEntitiesDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_entities_detection_job.py` |
| `DescribeEntitiesDetectionJobErrorBody` | `amazon_comprehend/errors/describe_entities_detection_job_error.py` |

### client.amazon_comprehend.describe_entity_recognizer

- **Route**: `POST /#DescribeEntityRecognizer`
- **Auth**: `sigv4`
- **Signature**: `def describe_entity_recognizer(x_amz_target: XAmzTargetDescribeEntityRecognizerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEntityRecognizerErrorBody]`
- **Error**: `DescribeEntityRecognizerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEntityRecognizerOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_entity_recognizer.py` |
| `DescribeEntityRecognizerErrorBody` | `amazon_comprehend/errors/describe_entity_recognizer_error.py` |

### client.amazon_comprehend.describe_events_detection_job

- **Route**: `POST /#DescribeEventsDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def describe_events_detection_job(x_amz_target: XAmzTargetDescribeEventsDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventsDetectionJobErrorBody]`
- **Error**: `DescribeEventsDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEventsDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_events_detection_job.py` |
| `DescribeEventsDetectionJobErrorBody` | `amazon_comprehend/errors/describe_events_detection_job_error.py` |

### client.amazon_comprehend.describe_flywheel

- **Route**: `POST /#DescribeFlywheel`
- **Auth**: `sigv4`
- **Signature**: `def describe_flywheel(x_amz_target: XAmzTargetDescribeFlywheelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFlywheelErrorBody]`
- **Error**: `DescribeFlywheelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFlywheelOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_flywheel.py` |
| `DescribeFlywheelErrorBody` | `amazon_comprehend/errors/describe_flywheel_error.py` |

### client.amazon_comprehend.describe_flywheel_iteration

- **Route**: `POST /#DescribeFlywheelIteration`
- **Auth**: `sigv4`
- **Signature**: `def describe_flywheel_iteration(x_amz_target: XAmzTargetDescribeFlywheelIterationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFlywheelIterationErrorBody]`
- **Error**: `DescribeFlywheelIterationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFlywheelIterationOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_flywheel_iteration.py` |
| `DescribeFlywheelIterationErrorBody` | `amazon_comprehend/errors/describe_flywheel_iteration_error.py` |

### client.amazon_comprehend.describe_key_phrases_detection_job

- **Route**: `POST /#DescribeKeyPhrasesDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def describe_key_phrases_detection_job(x_amz_target: XAmzTargetDescribeKeyPhrasesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeKeyPhrasesDetectionJobErrorBody]`
- **Error**: `DescribeKeyPhrasesDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeKeyPhrasesDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_key_phrases_detection_job.py` |
| `DescribeKeyPhrasesDetectionJobErrorBody` | `amazon_comprehend/errors/describe_key_phrases_detection_job_error.py` |

### client.amazon_comprehend.describe_pii_entities_detection_job

- **Route**: `POST /#DescribePiiEntitiesDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def describe_pii_entities_detection_job(x_amz_target: XAmzTargetDescribePiiEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePiiEntitiesDetectionJobErrorBody]`
- **Error**: `DescribePiiEntitiesDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePiiEntitiesDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_pii_entities_detection_job.py` |
| `DescribePiiEntitiesDetectionJobErrorBody` | `amazon_comprehend/errors/describe_pii_entities_detection_job_error.py` |

### client.amazon_comprehend.describe_resource_policy

- **Route**: `POST /#DescribeResourcePolicy`
- **Auth**: `sigv4`
- **Signature**: `def describe_resource_policy(x_amz_target: XAmzTargetDescribeResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeResourcePolicyErrorBody]`
- **Error**: `DescribeResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeResourcePolicyOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_resource_policy.py` |
| `DescribeResourcePolicyErrorBody` | `amazon_comprehend/errors/describe_resource_policy_error.py` |

### client.amazon_comprehend.describe_sentiment_detection_job

- **Route**: `POST /#DescribeSentimentDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def describe_sentiment_detection_job(x_amz_target: XAmzTargetDescribeSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSentimentDetectionJobErrorBody]`
- **Error**: `DescribeSentimentDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeSentimentDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_sentiment_detection_job.py` |
| `DescribeSentimentDetectionJobErrorBody` | `amazon_comprehend/errors/describe_sentiment_detection_job_error.py` |

### client.amazon_comprehend.describe_targeted_sentiment_detection_job

- **Route**: `POST /#DescribeTargetedSentimentDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def describe_targeted_sentiment_detection_job(x_amz_target: XAmzTargetDescribeTargetedSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTargetedSentimentDetectionJobErrorBody]`
- **Error**: `DescribeTargetedSentimentDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTargetedSentimentDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_targeted_sentiment_detection_job.py` |
| `DescribeTargetedSentimentDetectionJobErrorBody` | `amazon_comprehend/errors/describe_targeted_sentiment_detection_job_error.py` |

### client.amazon_comprehend.describe_topics_detection_job

- **Route**: `POST /#DescribeTopicsDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def describe_topics_detection_job(x_amz_target: XAmzTargetDescribeTopicsDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTopicsDetectionJobErrorBody]`
- **Error**: `DescribeTopicsDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTopicsDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_describe_topics_detection_job.py` |
| `DescribeTopicsDetectionJobErrorBody` | `amazon_comprehend/errors/describe_topics_detection_job_error.py` |

### client.amazon_comprehend.detect_dominant_language

- **Route**: `POST /#DetectDominantLanguage`
- **Auth**: `sigv4`
- **Signature**: `def detect_dominant_language(x_amz_target: XAmzTargetDetectDominantLanguageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectDominantLanguageErrorBody]`
- **Error**: `DetectDominantLanguageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectDominantLanguageOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_dominant_language.py` |
| `DetectDominantLanguageErrorBody` | `amazon_comprehend/errors/detect_dominant_language_error.py` |

### client.amazon_comprehend.detect_entities

- **Route**: `POST /#DetectEntities`
- **Auth**: `sigv4`
- **Signature**: `def detect_entities(x_amz_target: XAmzTargetDetectEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectEntitiesErrorBody]`
- **Error**: `DetectEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectEntitiesOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_entities.py` |
| `DetectEntitiesErrorBody` | `amazon_comprehend/errors/detect_entities_error.py` |

### client.amazon_comprehend.detect_key_phrases

- **Route**: `POST /#DetectKeyPhrases`
- **Auth**: `sigv4`
- **Signature**: `def detect_key_phrases(x_amz_target: XAmzTargetDetectKeyPhrasesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectKeyPhrasesErrorBody]`
- **Error**: `DetectKeyPhrasesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectKeyPhrasesOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_key_phrases.py` |
| `DetectKeyPhrasesErrorBody` | `amazon_comprehend/errors/detect_key_phrases_error.py` |

### client.amazon_comprehend.detect_pii_entities

- **Route**: `POST /#DetectPiiEntities`
- **Auth**: `sigv4`
- **Signature**: `def detect_pii_entities(x_amz_target: XAmzTargetDetectPiiEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectPiiEntitiesErrorBody]`
- **Error**: `DetectPiiEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectPiiEntitiesOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_pii_entities.py` |
| `DetectPiiEntitiesErrorBody` | `amazon_comprehend/errors/detect_pii_entities_error.py` |

### client.amazon_comprehend.detect_sentiment

- **Route**: `POST /#DetectSentiment`
- **Auth**: `sigv4`
- **Signature**: `def detect_sentiment(x_amz_target: XAmzTargetDetectSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectSentimentErrorBody]`
- **Error**: `DetectSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectSentimentOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_sentiment.py` |
| `DetectSentimentErrorBody` | `amazon_comprehend/errors/detect_sentiment_error.py` |

### client.amazon_comprehend.detect_syntax

- **Route**: `POST /#DetectSyntax`
- **Auth**: `sigv4`
- **Signature**: `def detect_syntax(x_amz_target: XAmzTargetDetectSyntaxOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectSyntaxErrorBody]`
- **Error**: `DetectSyntaxErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectSyntaxOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_syntax.py` |
| `DetectSyntaxErrorBody` | `amazon_comprehend/errors/detect_syntax_error.py` |

### client.amazon_comprehend.detect_targeted_sentiment

- **Route**: `POST /#DetectTargetedSentiment`
- **Auth**: `sigv4`
- **Signature**: `def detect_targeted_sentiment(x_amz_target: XAmzTargetDetectTargetedSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetectTargetedSentimentErrorBody]`
- **Error**: `DetectTargetedSentimentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetectTargetedSentimentOrStr` | `amazon_comprehend/models/enums/x_amz_target_detect_targeted_sentiment.py` |
| `DetectTargetedSentimentErrorBody` | `amazon_comprehend/errors/detect_targeted_sentiment_error.py` |

### client.amazon_comprehend.import_model

- **Route**: `POST /#ImportModel`
- **Auth**: `sigv4`
- **Signature**: `def import_model(x_amz_target: XAmzTargetImportModelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ImportModelErrorBody]`
- **Error**: `ImportModelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetImportModelOrStr` | `amazon_comprehend/models/enums/x_amz_target_import_model.py` |
| `ImportModelErrorBody` | `amazon_comprehend/errors/import_model_error.py` |

### client.amazon_comprehend.list_datasets

- **Route**: `POST /#ListDatasets`
- **Auth**: `sigv4`
- **Signature**: `def list_datasets(x_amz_target: XAmzTargetListDatasetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDatasetsErrorBody]`
- **Error**: `ListDatasetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDatasetsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_datasets.py` |
| `ListDatasetsErrorBody` | `amazon_comprehend/errors/list_datasets_error.py` |

### client.amazon_comprehend.list_document_classification_jobs

- **Route**: `POST /#ListDocumentClassificationJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_document_classification_jobs(x_amz_target: XAmzTargetListDocumentClassificationJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDocumentClassificationJobsErrorBody]`
- **Error**: `ListDocumentClassificationJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDocumentClassificationJobsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_document_classification_jobs.py` |
| `ListDocumentClassificationJobsErrorBody` | `amazon_comprehend/errors/list_document_classification_jobs_error.py` |

### client.amazon_comprehend.list_document_classifier_summaries

- **Route**: `POST /#ListDocumentClassifierSummaries`
- **Auth**: `sigv4`
- **Signature**: `def list_document_classifier_summaries(x_amz_target: XAmzTargetListDocumentClassifierSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDocumentClassifierSummariesErrorBody]`
- **Error**: `ListDocumentClassifierSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDocumentClassifierSummariesOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_document_classifier_summaries.py` |
| `ListDocumentClassifierSummariesErrorBody` | `amazon_comprehend/errors/list_document_classifier_summaries_error.py` |

### client.amazon_comprehend.list_document_classifiers

- **Route**: `POST /#ListDocumentClassifiers`
- **Auth**: `sigv4`
- **Signature**: `def list_document_classifiers(x_amz_target: XAmzTargetListDocumentClassifiersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDocumentClassifiersErrorBody]`
- **Error**: `ListDocumentClassifiersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDocumentClassifiersOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_document_classifiers.py` |
| `ListDocumentClassifiersErrorBody` | `amazon_comprehend/errors/list_document_classifiers_error.py` |

### client.amazon_comprehend.list_dominant_language_detection_jobs

- **Route**: `POST /#ListDominantLanguageDetectionJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_dominant_language_detection_jobs(x_amz_target: XAmzTargetListDominantLanguageDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDominantLanguageDetectionJobsErrorBody]`
- **Error**: `ListDominantLanguageDetectionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDominantLanguageDetectionJobsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_dominant_language_detection_jobs.py` |
| `ListDominantLanguageDetectionJobsErrorBody` | `amazon_comprehend/errors/list_dominant_language_detection_jobs_error.py` |

### client.amazon_comprehend.list_endpoints

- **Route**: `POST /#ListEndpoints`
- **Auth**: `sigv4`
- **Signature**: `def list_endpoints(x_amz_target: XAmzTargetListEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEndpointsErrorBody]`
- **Error**: `ListEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEndpointsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_endpoints.py` |
| `ListEndpointsErrorBody` | `amazon_comprehend/errors/list_endpoints_error.py` |

### client.amazon_comprehend.list_entities_detection_jobs

- **Route**: `POST /#ListEntitiesDetectionJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_entities_detection_jobs(x_amz_target: XAmzTargetListEntitiesDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEntitiesDetectionJobsErrorBody]`
- **Error**: `ListEntitiesDetectionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEntitiesDetectionJobsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_entities_detection_jobs.py` |
| `ListEntitiesDetectionJobsErrorBody` | `amazon_comprehend/errors/list_entities_detection_jobs_error.py` |

### client.amazon_comprehend.list_entity_recognizer_summaries

- **Route**: `POST /#ListEntityRecognizerSummaries`
- **Auth**: `sigv4`
- **Signature**: `def list_entity_recognizer_summaries(x_amz_target: XAmzTargetListEntityRecognizerSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEntityRecognizerSummariesErrorBody]`
- **Error**: `ListEntityRecognizerSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEntityRecognizerSummariesOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_entity_recognizer_summaries.py` |
| `ListEntityRecognizerSummariesErrorBody` | `amazon_comprehend/errors/list_entity_recognizer_summaries_error.py` |

### client.amazon_comprehend.list_entity_recognizers

- **Route**: `POST /#ListEntityRecognizers`
- **Auth**: `sigv4`
- **Signature**: `def list_entity_recognizers(x_amz_target: XAmzTargetListEntityRecognizersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEntityRecognizersErrorBody]`
- **Error**: `ListEntityRecognizersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEntityRecognizersOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_entity_recognizers.py` |
| `ListEntityRecognizersErrorBody` | `amazon_comprehend/errors/list_entity_recognizers_error.py` |

### client.amazon_comprehend.list_events_detection_jobs

- **Route**: `POST /#ListEventsDetectionJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_events_detection_jobs(x_amz_target: XAmzTargetListEventsDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEventsDetectionJobsErrorBody]`
- **Error**: `ListEventsDetectionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEventsDetectionJobsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_events_detection_jobs.py` |
| `ListEventsDetectionJobsErrorBody` | `amazon_comprehend/errors/list_events_detection_jobs_error.py` |

### client.amazon_comprehend.list_flywheel_iteration_history

- **Route**: `POST /#ListFlywheelIterationHistory`
- **Auth**: `sigv4`
- **Signature**: `def list_flywheel_iteration_history(x_amz_target: XAmzTargetListFlywheelIterationHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFlywheelIterationHistoryErrorBody]`
- **Error**: `ListFlywheelIterationHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFlywheelIterationHistoryOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_flywheel_iteration_history.py` |
| `ListFlywheelIterationHistoryErrorBody` | `amazon_comprehend/errors/list_flywheel_iteration_history_error.py` |

### client.amazon_comprehend.list_flywheels

- **Route**: `POST /#ListFlywheels`
- **Auth**: `sigv4`
- **Signature**: `def list_flywheels(x_amz_target: XAmzTargetListFlywheelsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFlywheelsErrorBody]`
- **Error**: `ListFlywheelsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFlywheelsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_flywheels.py` |
| `ListFlywheelsErrorBody` | `amazon_comprehend/errors/list_flywheels_error.py` |

### client.amazon_comprehend.list_key_phrases_detection_jobs

- **Route**: `POST /#ListKeyPhrasesDetectionJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_key_phrases_detection_jobs(x_amz_target: XAmzTargetListKeyPhrasesDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListKeyPhrasesDetectionJobsErrorBody]`
- **Error**: `ListKeyPhrasesDetectionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListKeyPhrasesDetectionJobsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_key_phrases_detection_jobs.py` |
| `ListKeyPhrasesDetectionJobsErrorBody` | `amazon_comprehend/errors/list_key_phrases_detection_jobs_error.py` |

### client.amazon_comprehend.list_pii_entities_detection_jobs

- **Route**: `POST /#ListPiiEntitiesDetectionJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_pii_entities_detection_jobs(x_amz_target: XAmzTargetListPiiEntitiesDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPiiEntitiesDetectionJobsErrorBody]`
- **Error**: `ListPiiEntitiesDetectionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPiiEntitiesDetectionJobsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_pii_entities_detection_jobs.py` |
| `ListPiiEntitiesDetectionJobsErrorBody` | `amazon_comprehend/errors/list_pii_entities_detection_jobs_error.py` |

### client.amazon_comprehend.list_sentiment_detection_jobs

- **Route**: `POST /#ListSentimentDetectionJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_sentiment_detection_jobs(x_amz_target: XAmzTargetListSentimentDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSentimentDetectionJobsErrorBody]`
- **Error**: `ListSentimentDetectionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSentimentDetectionJobsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_sentiment_detection_jobs.py` |
| `ListSentimentDetectionJobsErrorBody` | `amazon_comprehend/errors/list_sentiment_detection_jobs_error.py` |

### client.amazon_comprehend.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_comprehend/errors/list_tags_for_resource_error.py` |

### client.amazon_comprehend.list_targeted_sentiment_detection_jobs

- **Route**: `POST /#ListTargetedSentimentDetectionJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_targeted_sentiment_detection_jobs(x_amz_target: XAmzTargetListTargetedSentimentDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTargetedSentimentDetectionJobsErrorBody]`
- **Error**: `ListTargetedSentimentDetectionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTargetedSentimentDetectionJobsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_targeted_sentiment_detection_jobs.py` |
| `ListTargetedSentimentDetectionJobsErrorBody` | `amazon_comprehend/errors/list_targeted_sentiment_detection_jobs_error.py` |

### client.amazon_comprehend.list_topics_detection_jobs

- **Route**: `POST /#ListTopicsDetectionJobs`
- **Auth**: `sigv4`
- **Signature**: `def list_topics_detection_jobs(x_amz_target: XAmzTargetListTopicsDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTopicsDetectionJobsErrorBody]`
- **Error**: `ListTopicsDetectionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTopicsDetectionJobsOrStr` | `amazon_comprehend/models/enums/x_amz_target_list_topics_detection_jobs.py` |
| `ListTopicsDetectionJobsErrorBody` | `amazon_comprehend/errors/list_topics_detection_jobs_error.py` |

### client.amazon_comprehend.put_resource_policy

- **Route**: `POST /#PutResourcePolicy`
- **Auth**: `sigv4`
- **Signature**: `def put_resource_policy(x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutResourcePolicyErrorBody]`
- **Error**: `PutResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutResourcePolicyOrStr` | `amazon_comprehend/models/enums/x_amz_target_put_resource_policy.py` |
| `PutResourcePolicyErrorBody` | `amazon_comprehend/errors/put_resource_policy_error.py` |

### client.amazon_comprehend.start_document_classification_job

- **Route**: `POST /#StartDocumentClassificationJob`
- **Auth**: `sigv4`
- **Signature**: `def start_document_classification_job(x_amz_target: XAmzTargetStartDocumentClassificationJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartDocumentClassificationJobErrorBody]`
- **Error**: `StartDocumentClassificationJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartDocumentClassificationJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_start_document_classification_job.py` |
| `StartDocumentClassificationJobErrorBody` | `amazon_comprehend/errors/start_document_classification_job_error.py` |

### client.amazon_comprehend.start_dominant_language_detection_job

- **Route**: `POST /#StartDominantLanguageDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def start_dominant_language_detection_job(x_amz_target: XAmzTargetStartDominantLanguageDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartDominantLanguageDetectionJobErrorBody]`
- **Error**: `StartDominantLanguageDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartDominantLanguageDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_start_dominant_language_detection_job.py` |
| `StartDominantLanguageDetectionJobErrorBody` | `amazon_comprehend/errors/start_dominant_language_detection_job_error.py` |

### client.amazon_comprehend.start_entities_detection_job

- **Route**: `POST /#StartEntitiesDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def start_entities_detection_job(x_amz_target: XAmzTargetStartEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartEntitiesDetectionJobErrorBody]`
- **Error**: `StartEntitiesDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartEntitiesDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_start_entities_detection_job.py` |
| `StartEntitiesDetectionJobErrorBody` | `amazon_comprehend/errors/start_entities_detection_job_error.py` |

### client.amazon_comprehend.start_events_detection_job

- **Route**: `POST /#StartEventsDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def start_events_detection_job(x_amz_target: XAmzTargetStartEventsDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartEventsDetectionJobErrorBody]`
- **Error**: `StartEventsDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartEventsDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_start_events_detection_job.py` |
| `StartEventsDetectionJobErrorBody` | `amazon_comprehend/errors/start_events_detection_job_error.py` |

### client.amazon_comprehend.start_flywheel_iteration

- **Route**: `POST /#StartFlywheelIteration`
- **Auth**: `sigv4`
- **Signature**: `def start_flywheel_iteration(x_amz_target: XAmzTargetStartFlywheelIterationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartFlywheelIterationErrorBody]`
- **Error**: `StartFlywheelIterationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartFlywheelIterationOrStr` | `amazon_comprehend/models/enums/x_amz_target_start_flywheel_iteration.py` |
| `StartFlywheelIterationErrorBody` | `amazon_comprehend/errors/start_flywheel_iteration_error.py` |

### client.amazon_comprehend.start_key_phrases_detection_job

- **Route**: `POST /#StartKeyPhrasesDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def start_key_phrases_detection_job(x_amz_target: XAmzTargetStartKeyPhrasesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartKeyPhrasesDetectionJobErrorBody]`
- **Error**: `StartKeyPhrasesDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartKeyPhrasesDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_start_key_phrases_detection_job.py` |
| `StartKeyPhrasesDetectionJobErrorBody` | `amazon_comprehend/errors/start_key_phrases_detection_job_error.py` |

### client.amazon_comprehend.start_pii_entities_detection_job

- **Route**: `POST /#StartPiiEntitiesDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def start_pii_entities_detection_job(x_amz_target: XAmzTargetStartPiiEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartPiiEntitiesDetectionJobErrorBody]`
- **Error**: `StartPiiEntitiesDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartPiiEntitiesDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_start_pii_entities_detection_job.py` |
| `StartPiiEntitiesDetectionJobErrorBody` | `amazon_comprehend/errors/start_pii_entities_detection_job_error.py` |

### client.amazon_comprehend.start_sentiment_detection_job

- **Route**: `POST /#StartSentimentDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def start_sentiment_detection_job(x_amz_target: XAmzTargetStartSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartSentimentDetectionJobErrorBody]`
- **Error**: `StartSentimentDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartSentimentDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_start_sentiment_detection_job.py` |
| `StartSentimentDetectionJobErrorBody` | `amazon_comprehend/errors/start_sentiment_detection_job_error.py` |

### client.amazon_comprehend.start_targeted_sentiment_detection_job

- **Route**: `POST /#StartTargetedSentimentDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def start_targeted_sentiment_detection_job(x_amz_target: XAmzTargetStartTargetedSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartTargetedSentimentDetectionJobErrorBody]`
- **Error**: `StartTargetedSentimentDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartTargetedSentimentDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_start_targeted_sentiment_detection_job.py` |
| `StartTargetedSentimentDetectionJobErrorBody` | `amazon_comprehend/errors/start_targeted_sentiment_detection_job_error.py` |

### client.amazon_comprehend.start_topics_detection_job

- **Route**: `POST /#StartTopicsDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def start_topics_detection_job(x_amz_target: XAmzTargetStartTopicsDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartTopicsDetectionJobErrorBody]`
- **Error**: `StartTopicsDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartTopicsDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_start_topics_detection_job.py` |
| `StartTopicsDetectionJobErrorBody` | `amazon_comprehend/errors/start_topics_detection_job_error.py` |

### client.amazon_comprehend.stop_dominant_language_detection_job

- **Route**: `POST /#StopDominantLanguageDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def stop_dominant_language_detection_job(x_amz_target: XAmzTargetStopDominantLanguageDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopDominantLanguageDetectionJobErrorBody]`
- **Error**: `StopDominantLanguageDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopDominantLanguageDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_stop_dominant_language_detection_job.py` |
| `StopDominantLanguageDetectionJobErrorBody` | `amazon_comprehend/errors/stop_dominant_language_detection_job_error.py` |

### client.amazon_comprehend.stop_entities_detection_job

- **Route**: `POST /#StopEntitiesDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def stop_entities_detection_job(x_amz_target: XAmzTargetStopEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopEntitiesDetectionJobErrorBody]`
- **Error**: `StopEntitiesDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopEntitiesDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_stop_entities_detection_job.py` |
| `StopEntitiesDetectionJobErrorBody` | `amazon_comprehend/errors/stop_entities_detection_job_error.py` |

### client.amazon_comprehend.stop_events_detection_job

- **Route**: `POST /#StopEventsDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def stop_events_detection_job(x_amz_target: XAmzTargetStopEventsDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopEventsDetectionJobErrorBody]`
- **Error**: `StopEventsDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopEventsDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_stop_events_detection_job.py` |
| `StopEventsDetectionJobErrorBody` | `amazon_comprehend/errors/stop_events_detection_job_error.py` |

### client.amazon_comprehend.stop_key_phrases_detection_job

- **Route**: `POST /#StopKeyPhrasesDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def stop_key_phrases_detection_job(x_amz_target: XAmzTargetStopKeyPhrasesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopKeyPhrasesDetectionJobErrorBody]`
- **Error**: `StopKeyPhrasesDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopKeyPhrasesDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_stop_key_phrases_detection_job.py` |
| `StopKeyPhrasesDetectionJobErrorBody` | `amazon_comprehend/errors/stop_key_phrases_detection_job_error.py` |

### client.amazon_comprehend.stop_pii_entities_detection_job

- **Route**: `POST /#StopPiiEntitiesDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def stop_pii_entities_detection_job(x_amz_target: XAmzTargetStopPiiEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopPiiEntitiesDetectionJobErrorBody]`
- **Error**: `StopPiiEntitiesDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopPiiEntitiesDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_stop_pii_entities_detection_job.py` |
| `StopPiiEntitiesDetectionJobErrorBody` | `amazon_comprehend/errors/stop_pii_entities_detection_job_error.py` |

### client.amazon_comprehend.stop_sentiment_detection_job

- **Route**: `POST /#StopSentimentDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def stop_sentiment_detection_job(x_amz_target: XAmzTargetStopSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopSentimentDetectionJobErrorBody]`
- **Error**: `StopSentimentDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopSentimentDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_stop_sentiment_detection_job.py` |
| `StopSentimentDetectionJobErrorBody` | `amazon_comprehend/errors/stop_sentiment_detection_job_error.py` |

### client.amazon_comprehend.stop_targeted_sentiment_detection_job

- **Route**: `POST /#StopTargetedSentimentDetectionJob`
- **Auth**: `sigv4`
- **Signature**: `def stop_targeted_sentiment_detection_job(x_amz_target: XAmzTargetStopTargetedSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopTargetedSentimentDetectionJobErrorBody]`
- **Error**: `StopTargetedSentimentDetectionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopTargetedSentimentDetectionJobOrStr` | `amazon_comprehend/models/enums/x_amz_target_stop_targeted_sentiment_detection_job.py` |
| `StopTargetedSentimentDetectionJobErrorBody` | `amazon_comprehend/errors/stop_targeted_sentiment_detection_job_error.py` |

### client.amazon_comprehend.stop_training_document_classifier

- **Route**: `POST /#StopTrainingDocumentClassifier`
- **Auth**: `sigv4`
- **Signature**: `def stop_training_document_classifier(x_amz_target: XAmzTargetStopTrainingDocumentClassifierOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopTrainingDocumentClassifierErrorBody]`
- **Error**: `StopTrainingDocumentClassifierErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopTrainingDocumentClassifierOrStr` | `amazon_comprehend/models/enums/x_amz_target_stop_training_document_classifier.py` |
| `StopTrainingDocumentClassifierErrorBody` | `amazon_comprehend/errors/stop_training_document_classifier_error.py` |

### client.amazon_comprehend.stop_training_entity_recognizer

- **Route**: `POST /#StopTrainingEntityRecognizer`
- **Auth**: `sigv4`
- **Signature**: `def stop_training_entity_recognizer(x_amz_target: XAmzTargetStopTrainingEntityRecognizerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopTrainingEntityRecognizerErrorBody]`
- **Error**: `StopTrainingEntityRecognizerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopTrainingEntityRecognizerOrStr` | `amazon_comprehend/models/enums/x_amz_target_stop_training_entity_recognizer.py` |
| `StopTrainingEntityRecognizerErrorBody` | `amazon_comprehend/errors/stop_training_entity_recognizer_error.py` |

### client.amazon_comprehend.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_comprehend/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_comprehend/errors/tag_resource_error.py` |

### client.amazon_comprehend.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_comprehend/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_comprehend/errors/untag_resource_error.py` |

### client.amazon_comprehend.update_endpoint

- **Route**: `POST /#UpdateEndpoint`
- **Auth**: `sigv4`
- **Signature**: `def update_endpoint(x_amz_target: XAmzTargetUpdateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateEndpointErrorBody]`
- **Error**: `UpdateEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateEndpointOrStr` | `amazon_comprehend/models/enums/x_amz_target_update_endpoint.py` |
| `UpdateEndpointErrorBody` | `amazon_comprehend/errors/update_endpoint_error.py` |

### client.amazon_comprehend.update_flywheel

- **Route**: `POST /#UpdateFlywheel`
- **Auth**: `sigv4`
- **Signature**: `def update_flywheel(x_amz_target: XAmzTargetUpdateFlywheelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFlywheelErrorBody]`
- **Error**: `UpdateFlywheelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFlywheelOrStr` | `amazon_comprehend/models/enums/x_amz_target_update_flywheel.py` |
| `UpdateFlywheelErrorBody` | `amazon_comprehend/errors/update_flywheel_error.py` |

