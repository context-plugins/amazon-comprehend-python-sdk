# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonComprehendClient](amazon_comprehend/client.py)

## AmazonComprehend

> Source: [AmazonComprehend](amazon_comprehend/apis/amazon_comprehend.py)

<details>
<summary><code>def batch_detect_dominant_language(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDetectDominantLanguageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Determines the dominant language of the input text for a batch of documents. For a list of languages that Amazon Comprehend can detect, see Amazon Comprehend Supported Languages.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.batch_detect_dominant_language(
    XAmzTarget.COMPREHEND_20171127_BATCH_DETECT_DOMINANT_LANGUAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectDominantLanguageErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.batch_detect_dominant_language(
    XAmzTarget.COMPREHEND_20171127_BATCH_DETECT_DOMINANT_LANGUAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectDominantLanguageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_comprehend/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [BatchDetectDominantLanguageErrorBody](amazon_comprehend/errors/batch_detect_dominant_language_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDetectDominantLanguageErrorBody](amazon_comprehend/errors/batch_detect_dominant_language_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_detect_entities(x_amz_target: XAmzTargetBatchDetectEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDetectEntitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects the text of a batch of documents for named entities and returns information about them. For more information about named entities, see Entities in the Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.batch_detect_entities(
    XAmzTargetBatchDetectEntities.COMPREHEND_20171127_BATCH_DETECT_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectEntitiesErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.batch_detect_entities(
    XAmzTargetBatchDetectEntities.COMPREHEND_20171127_BATCH_DETECT_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectEntitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDetectEntitiesOrStr](amazon_comprehend/models/enums/x_amz_target_batch_detect_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [BatchDetectEntitiesErrorBody](amazon_comprehend/errors/batch_detect_entities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDetectEntitiesErrorBody](amazon_comprehend/errors/batch_detect_entities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_detect_key_phrases(x_amz_target: XAmzTargetBatchDetectKeyPhrasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDetectKeyPhrasesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detects the key noun phrases found in a batch of documents.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.batch_detect_key_phrases(
    XAmzTargetBatchDetectKeyPhrases.COMPREHEND_20171127_BATCH_DETECT_KEY_PHRASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectKeyPhrasesErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.batch_detect_key_phrases(
    XAmzTargetBatchDetectKeyPhrases.COMPREHEND_20171127_BATCH_DETECT_KEY_PHRASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectKeyPhrasesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDetectKeyPhrasesOrStr](amazon_comprehend/models/enums/x_amz_target_batch_detect_key_phrases.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [BatchDetectKeyPhrasesErrorBody](amazon_comprehend/errors/batch_detect_key_phrases_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDetectKeyPhrasesErrorBody](amazon_comprehend/errors/batch_detect_key_phrases_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_detect_sentiment(x_amz_target: XAmzTargetBatchDetectSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDetectSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects a batch of documents and returns an inference of the prevailing sentiment, POSITIVE, NEUTRAL, MIXED, or NEGATIVE, in each one.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.batch_detect_sentiment(
    XAmzTargetBatchDetectSentiment.COMPREHEND_20171127_BATCH_DETECT_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectSentimentErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.batch_detect_sentiment(
    XAmzTargetBatchDetectSentiment.COMPREHEND_20171127_BATCH_DETECT_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDetectSentimentOrStr](amazon_comprehend/models/enums/x_amz_target_batch_detect_sentiment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [BatchDetectSentimentErrorBody](amazon_comprehend/errors/batch_detect_sentiment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDetectSentimentErrorBody](amazon_comprehend/errors/batch_detect_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_detect_syntax(x_amz_target: XAmzTargetBatchDetectSyntaxOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDetectSyntaxErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects the text of a batch of documents for the syntax and part of speech of the words in the document and returns information about them. For more information, see Syntax in the Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.batch_detect_syntax(
    XAmzTargetBatchDetectSyntax.COMPREHEND_20171127_BATCH_DETECT_SYNTAX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectSyntaxErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.batch_detect_syntax(
    XAmzTargetBatchDetectSyntax.COMPREHEND_20171127_BATCH_DETECT_SYNTAX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectSyntaxErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDetectSyntaxOrStr](amazon_comprehend/models/enums/x_amz_target_batch_detect_syntax.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [BatchDetectSyntaxErrorBody](amazon_comprehend/errors/batch_detect_syntax_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDetectSyntaxErrorBody](amazon_comprehend/errors/batch_detect_syntax_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_detect_targeted_sentiment(x_amz_target: XAmzTargetBatchDetectTargetedSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDetectTargetedSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects a batch of documents and returns a sentiment analysis for each entity identified in the documents. For more information about targeted sentiment, see Targeted sentiment in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.batch_detect_targeted_sentiment(
    XAmzTargetBatchDetectTargetedSentiment.COMPREHEND_20171127_BATCH_DETECT_TARGETED_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectTargetedSentimentErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.batch_detect_targeted_sentiment(
    XAmzTargetBatchDetectTargetedSentiment.COMPREHEND_20171127_BATCH_DETECT_TARGETED_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDetectTargetedSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDetectTargetedSentimentOrStr](amazon_comprehend/models/enums/x_amz_target_batch_detect_targeted_sentiment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [BatchDetectTargetedSentimentErrorBody](amazon_comprehend/errors/batch_detect_targeted_sentiment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDetectTargetedSentimentErrorBody](amazon_comprehend/errors/batch_detect_targeted_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def classify_document(x_amz_target: XAmzTargetClassifyDocumentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ClassifyDocumentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a classification request to analyze a single document in real-time. ClassifyDocument supports the following model types: Custom classifier - a custom model that you have created and trained. For input, you can provide plain text, a single-page document (PDF, Word, or image), or Amazon Textract API output. For more information, see Custom classification in the Amazon Comprehend Developer Guide. Prompt safety classifier - Amazon Comprehend provides a pre-trained model for classifying input prompts for generative AI applications. For input, you provide English plain text input. For prompt safety classification, the response includes only the Classes field. For more information about prompt safety classifiers, see Prompt safety classification in the Amazon Comprehend Developer Guide. If the system detects errors while processing a page in the input document, the API response includes an Errors field that describes the errors. If the system detects a document-level error in your input document, the API returns an InvalidRequestException error response. For details about this exception, see Errors in semi-structured documents in the Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.classify_document(
    XAmzTargetClassifyDocument.COMPREHEND_20171127_CLASSIFY_DOCUMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClassifyDocumentErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.classify_document(
    XAmzTargetClassifyDocument.COMPREHEND_20171127_CLASSIFY_DOCUMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClassifyDocumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetClassifyDocumentOrStr](amazon_comprehend/models/enums/x_amz_target_classify_document.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ClassifyDocumentErrorBody](amazon_comprehend/errors/classify_document_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ClassifyDocumentErrorBody](amazon_comprehend/errors/classify_document_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def contains_pii_entities(x_amz_target: XAmzTargetContainsPiiEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ContainsPiiEntitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Analyzes input text for the presence of personally identifiable information (PII) and returns the labels of identified PII entity types such as name, address, bank account number, or phone number.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.contains_pii_entities(
    XAmzTargetContainsPiiEntities.COMPREHEND_20171127_CONTAINS_PII_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ContainsPiiEntitiesErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.contains_pii_entities(
    XAmzTargetContainsPiiEntities.COMPREHEND_20171127_CONTAINS_PII_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ContainsPiiEntitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetContainsPiiEntitiesOrStr](amazon_comprehend/models/enums/x_amz_target_contains_pii_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ContainsPiiEntitiesErrorBody](amazon_comprehend/errors/contains_pii_entities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ContainsPiiEntitiesErrorBody](amazon_comprehend/errors/contains_pii_entities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_dataset(x_amz_target: XAmzTargetCreateDatasetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a dataset to upload training or test data for a model associated with a flywheel. For more information about datasets, see Flywheel overview in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.create_dataset(
    XAmzTargetCreateDataset.COMPREHEND_20171127_CREATE_DATASET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDatasetErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.create_dataset(
    XAmzTargetCreateDataset.COMPREHEND_20171127_CREATE_DATASET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDatasetOrStr](amazon_comprehend/models/enums/x_amz_target_create_dataset.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [CreateDatasetErrorBody](amazon_comprehend/errors/create_dataset_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDatasetErrorBody](amazon_comprehend/errors/create_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_document_classifier(x_amz_target: XAmzTargetCreateDocumentClassifierOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDocumentClassifierErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new document classifier that you can use to categorize documents. To create a classifier, you provide a set of training documents that are labeled with the categories that you want to use. For more information, see Training classifier models in the Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.create_document_classifier(
    XAmzTargetCreateDocumentClassifier.COMPREHEND_20171127_CREATE_DOCUMENT_CLASSIFIER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDocumentClassifierErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.create_document_classifier(
    XAmzTargetCreateDocumentClassifier.COMPREHEND_20171127_CREATE_DOCUMENT_CLASSIFIER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDocumentClassifierErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateDocumentClassifierOrStr](amazon_comprehend/models/enums/x_amz_target_create_document_classifier.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [CreateDocumentClassifierErrorBody](amazon_comprehend/errors/create_document_classifier_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDocumentClassifierErrorBody](amazon_comprehend/errors/create_document_classifier_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_endpoint(x_amz_target: XAmzTargetCreateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a model-specific endpoint for synchronous inference for a previously trained custom model For information about endpoints, see Managing endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.create_endpoint(
    XAmzTargetCreateEndpoint.COMPREHEND_20171127_CREATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEndpointErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.create_endpoint(
    XAmzTargetCreateEndpoint.COMPREHEND_20171127_CREATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateEndpointOrStr](amazon_comprehend/models/enums/x_amz_target_create_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [CreateEndpointErrorBody](amazon_comprehend/errors/create_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEndpointErrorBody](amazon_comprehend/errors/create_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_entity_recognizer(x_amz_target: XAmzTargetCreateEntityRecognizerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEntityRecognizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an entity recognizer using submitted files. After your CreateEntityRecognizer request is submitted, you can check job status using the DescribeEntityRecognizer API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.create_entity_recognizer(
    XAmzTargetCreateEntityRecognizer.COMPREHEND_20171127_CREATE_ENTITY_RECOGNIZER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEntityRecognizerErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.create_entity_recognizer(
    XAmzTargetCreateEntityRecognizer.COMPREHEND_20171127_CREATE_ENTITY_RECOGNIZER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEntityRecognizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateEntityRecognizerOrStr](amazon_comprehend/models/enums/x_amz_target_create_entity_recognizer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [CreateEntityRecognizerErrorBody](amazon_comprehend/errors/create_entity_recognizer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEntityRecognizerErrorBody](amazon_comprehend/errors/create_entity_recognizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_flywheel(x_amz_target: XAmzTargetCreateFlywheelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateFlywheelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A flywheel is an Amazon Web Services resource that orchestrates the ongoing training of a model for custom classification or custom entity recognition. You can create a flywheel to start with an existing trained model, or Comprehend can create and train a new model. When you create the flywheel, Comprehend creates a data lake in your account. The data lake holds the training data and test data for all versions of the model. To use a flywheel with an existing trained model, you specify the active model version. Comprehend copies the model's training data and test data into the flywheel's data lake. To use the flywheel with a new model, you need to provide a dataset for training data (and optional test data) when you create the flywheel. For more information about flywheels, see Flywheel overview in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.create_flywheel(
    XAmzTargetCreateFlywheel.COMPREHEND_20171127_CREATE_FLYWHEEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFlywheelErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.create_flywheel(
    XAmzTargetCreateFlywheel.COMPREHEND_20171127_CREATE_FLYWHEEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFlywheelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateFlywheelOrStr](amazon_comprehend/models/enums/x_amz_target_create_flywheel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [CreateFlywheelErrorBody](amazon_comprehend/errors/create_flywheel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateFlywheelErrorBody](amazon_comprehend/errors/create_flywheel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_document_classifier(x_amz_target: XAmzTargetDeleteDocumentClassifierOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDocumentClassifierErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a previously created document classifier Only those classifiers that are in terminated states (IN_ERROR, TRAINED) will be deleted. If an active inference job is using the model, a ResourceInUseException will be returned. This is an asynchronous action that puts the classifier into a DELETING state, and it is then removed by a background job. Once removed, the classifier disappears from your account and is no longer available for use.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.delete_document_classifier(
    XAmzTargetDeleteDocumentClassifier.COMPREHEND_20171127_DELETE_DOCUMENT_CLASSIFIER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDocumentClassifierErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.delete_document_classifier(
    XAmzTargetDeleteDocumentClassifier.COMPREHEND_20171127_DELETE_DOCUMENT_CLASSIFIER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDocumentClassifierErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDocumentClassifierOrStr](amazon_comprehend/models/enums/x_amz_target_delete_document_classifier.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DeleteDocumentClassifierErrorBody](amazon_comprehend/errors/delete_document_classifier_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDocumentClassifierErrorBody](amazon_comprehend/errors/delete_document_classifier_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_endpoint(x_amz_target: XAmzTargetDeleteEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a model-specific endpoint for a previously-trained custom model. All endpoints must be deleted in order for the model to be deleted. For information about endpoints, see Managing endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.delete_endpoint(
    XAmzTargetDeleteEndpoint.COMPREHEND_20171127_DELETE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEndpointErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.delete_endpoint(
    XAmzTargetDeleteEndpoint.COMPREHEND_20171127_DELETE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEndpointOrStr](amazon_comprehend/models/enums/x_amz_target_delete_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DeleteEndpointErrorBody](amazon_comprehend/errors/delete_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEndpointErrorBody](amazon_comprehend/errors/delete_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_entity_recognizer(x_amz_target: XAmzTargetDeleteEntityRecognizerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEntityRecognizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an entity recognizer. Only those recognizers that are in terminated states (IN_ERROR, TRAINED) will be deleted. If an active inference job is using the model, a ResourceInUseException will be returned. This is an asynchronous action that puts the recognizer into a DELETING state, and it is then removed by a background job. Once removed, the recognizer disappears from your account and is no longer available for use.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.delete_entity_recognizer(
    XAmzTargetDeleteEntityRecognizer.COMPREHEND_20171127_DELETE_ENTITY_RECOGNIZER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEntityRecognizerErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.delete_entity_recognizer(
    XAmzTargetDeleteEntityRecognizer.COMPREHEND_20171127_DELETE_ENTITY_RECOGNIZER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEntityRecognizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEntityRecognizerOrStr](amazon_comprehend/models/enums/x_amz_target_delete_entity_recognizer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DeleteEntityRecognizerErrorBody](amazon_comprehend/errors/delete_entity_recognizer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEntityRecognizerErrorBody](amazon_comprehend/errors/delete_entity_recognizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_flywheel(x_amz_target: XAmzTargetDeleteFlywheelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFlywheelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a flywheel. When you delete the flywheel, Amazon Comprehend does not delete the data lake or the model associated with the flywheel. For more information about flywheels, see Flywheel overview in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.delete_flywheel(
    XAmzTargetDeleteFlywheel.COMPREHEND_20171127_DELETE_FLYWHEEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFlywheelErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.delete_flywheel(
    XAmzTargetDeleteFlywheel.COMPREHEND_20171127_DELETE_FLYWHEEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFlywheelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteFlywheelOrStr](amazon_comprehend/models/enums/x_amz_target_delete_flywheel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DeleteFlywheelErrorBody](amazon_comprehend/errors/delete_flywheel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFlywheelErrorBody](amazon_comprehend/errors/delete_flywheel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resource_policy(x_amz_target: XAmzTargetDeleteResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a resource-based policy that is attached to a custom model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.delete_resource_policy(
    XAmzTargetDeleteResourcePolicy.COMPREHEND_20171127_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.delete_resource_policy(
    XAmzTargetDeleteResourcePolicy.COMPREHEND_20171127_DELETE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteResourcePolicyOrStr](amazon_comprehend/models/enums/x_amz_target_delete_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DeleteResourcePolicyErrorBody](amazon_comprehend/errors/delete_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourcePolicyErrorBody](amazon_comprehend/errors/delete_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_dataset(x_amz_target: XAmzTargetDescribeDatasetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the dataset that you specify. For more information about datasets, see Flywheel overview in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_dataset(
    XAmzTargetDescribeDataset.COMPREHEND_20171127_DESCRIBE_DATASET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDatasetErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_dataset(
    XAmzTargetDescribeDataset.COMPREHEND_20171127_DESCRIBE_DATASET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDatasetOrStr](amazon_comprehend/models/enums/x_amz_target_describe_dataset.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeDatasetErrorBody](amazon_comprehend/errors/describe_dataset_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDatasetErrorBody](amazon_comprehend/errors/describe_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_document_classification_job(x_amz_target: XAmzTargetDescribeDocumentClassificationJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDocumentClassificationJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the properties associated with a document classification job. Use this operation to get the status of a classification job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_document_classification_job(
    XAmzTargetDescribeDocumentClassificationJob.COMPREHEND_20171127_DESCRIBE_DOCUMENT_CLASSIFICATION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDocumentClassificationJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_document_classification_job(
    XAmzTargetDescribeDocumentClassificationJob.COMPREHEND_20171127_DESCRIBE_DOCUMENT_CLASSIFICATION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDocumentClassificationJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDocumentClassificationJobOrStr](amazon_comprehend/models/enums/x_amz_target_describe_document_classification_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeDocumentClassificationJobErrorBody](amazon_comprehend/errors/describe_document_classification_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDocumentClassificationJobErrorBody](amazon_comprehend/errors/describe_document_classification_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_document_classifier(x_amz_target: XAmzTargetDescribeDocumentClassifierOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDocumentClassifierErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the properties associated with a document classifier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_document_classifier(
    XAmzTargetDescribeDocumentClassifier.COMPREHEND_20171127_DESCRIBE_DOCUMENT_CLASSIFIER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDocumentClassifierErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_document_classifier(
    XAmzTargetDescribeDocumentClassifier.COMPREHEND_20171127_DESCRIBE_DOCUMENT_CLASSIFIER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDocumentClassifierErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDocumentClassifierOrStr](amazon_comprehend/models/enums/x_amz_target_describe_document_classifier.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeDocumentClassifierErrorBody](amazon_comprehend/errors/describe_document_classifier_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDocumentClassifierErrorBody](amazon_comprehend/errors/describe_document_classifier_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_dominant_language_detection_job(x_amz_target: XAmzTargetDescribeDominantLanguageDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDominantLanguageDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the properties associated with a dominant language detection job. Use this operation to get the status of a detection job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_dominant_language_detection_job(
    XAmzTargetDescribeDominantLanguageDetectionJob.COMPREHEND_20171127_DESCRIBE_DOMINANT_LANGUAGE_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDominantLanguageDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_dominant_language_detection_job(
    XAmzTargetDescribeDominantLanguageDetectionJob.COMPREHEND_20171127_DESCRIBE_DOMINANT_LANGUAGE_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDominantLanguageDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDominantLanguageDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_describe_dominant_language_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeDominantLanguageDetectionJobErrorBody](amazon_comprehend/errors/describe_dominant_language_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDominantLanguageDetectionJobErrorBody](amazon_comprehend/errors/describe_dominant_language_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_endpoint(x_amz_target: XAmzTargetDescribeEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the properties associated with a specific endpoint. Use this operation to get the status of an endpoint. For information about endpoints, see Managing endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_endpoint(
    XAmzTargetDescribeEndpoint.COMPREHEND_20171127_DESCRIBE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEndpointErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_endpoint(
    XAmzTargetDescribeEndpoint.COMPREHEND_20171127_DESCRIBE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEndpointOrStr](amazon_comprehend/models/enums/x_amz_target_describe_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeEndpointErrorBody](amazon_comprehend/errors/describe_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEndpointErrorBody](amazon_comprehend/errors/describe_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_entities_detection_job(x_amz_target: XAmzTargetDescribeEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEntitiesDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the properties associated with an entities detection job. Use this operation to get the status of a detection job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_entities_detection_job(
    XAmzTargetDescribeEntitiesDetectionJob.COMPREHEND_20171127_DESCRIBE_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEntitiesDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_entities_detection_job(
    XAmzTargetDescribeEntitiesDetectionJob.COMPREHEND_20171127_DESCRIBE_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEntitiesDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEntitiesDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_describe_entities_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeEntitiesDetectionJobErrorBody](amazon_comprehend/errors/describe_entities_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEntitiesDetectionJobErrorBody](amazon_comprehend/errors/describe_entities_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_entity_recognizer(x_amz_target: XAmzTargetDescribeEntityRecognizerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEntityRecognizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about an entity recognizer including status, S3 buckets containing training data, recognizer metadata, metrics, and so on.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_entity_recognizer(
    XAmzTargetDescribeEntityRecognizer.COMPREHEND_20171127_DESCRIBE_ENTITY_RECOGNIZER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEntityRecognizerErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_entity_recognizer(
    XAmzTargetDescribeEntityRecognizer.COMPREHEND_20171127_DESCRIBE_ENTITY_RECOGNIZER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEntityRecognizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEntityRecognizerOrStr](amazon_comprehend/models/enums/x_amz_target_describe_entity_recognizer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeEntityRecognizerErrorBody](amazon_comprehend/errors/describe_entity_recognizer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEntityRecognizerErrorBody](amazon_comprehend/errors/describe_entity_recognizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_events_detection_job(x_amz_target: XAmzTargetDescribeEventsDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventsDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the status and details of an events detection job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_events_detection_job(
    XAmzTargetDescribeEventsDetectionJob.COMPREHEND_20171127_DESCRIBE_EVENTS_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventsDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_events_detection_job(
    XAmzTargetDescribeEventsDetectionJob.COMPREHEND_20171127_DESCRIBE_EVENTS_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventsDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEventsDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_describe_events_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeEventsDetectionJobErrorBody](amazon_comprehend/errors/describe_events_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventsDetectionJobErrorBody](amazon_comprehend/errors/describe_events_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_flywheel(x_amz_target: XAmzTargetDescribeFlywheelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFlywheelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides configuration information about the flywheel. For more information about flywheels, see Flywheel overview in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_flywheel(
    XAmzTargetDescribeFlywheel.COMPREHEND_20171127_DESCRIBE_FLYWHEEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFlywheelErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_flywheel(
    XAmzTargetDescribeFlywheel.COMPREHEND_20171127_DESCRIBE_FLYWHEEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFlywheelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFlywheelOrStr](amazon_comprehend/models/enums/x_amz_target_describe_flywheel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeFlywheelErrorBody](amazon_comprehend/errors/describe_flywheel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFlywheelErrorBody](amazon_comprehend/errors/describe_flywheel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_flywheel_iteration(x_amz_target: XAmzTargetDescribeFlywheelIterationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFlywheelIterationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve the configuration properties of a flywheel iteration. For more information about flywheels, see Flywheel overview in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_flywheel_iteration(
    XAmzTargetDescribeFlywheelIteration.COMPREHEND_20171127_DESCRIBE_FLYWHEEL_ITERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFlywheelIterationErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_flywheel_iteration(
    XAmzTargetDescribeFlywheelIteration.COMPREHEND_20171127_DESCRIBE_FLYWHEEL_ITERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFlywheelIterationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFlywheelIterationOrStr](amazon_comprehend/models/enums/x_amz_target_describe_flywheel_iteration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeFlywheelIterationErrorBody](amazon_comprehend/errors/describe_flywheel_iteration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFlywheelIterationErrorBody](amazon_comprehend/errors/describe_flywheel_iteration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_key_phrases_detection_job(x_amz_target: XAmzTargetDescribeKeyPhrasesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeKeyPhrasesDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the properties associated with a key phrases detection job. Use this operation to get the status of a detection job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_key_phrases_detection_job(
    XAmzTargetDescribeKeyPhrasesDetectionJob.COMPREHEND_20171127_DESCRIBE_KEY_PHRASES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeKeyPhrasesDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_key_phrases_detection_job(
    XAmzTargetDescribeKeyPhrasesDetectionJob.COMPREHEND_20171127_DESCRIBE_KEY_PHRASES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeKeyPhrasesDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeKeyPhrasesDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_describe_key_phrases_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeKeyPhrasesDetectionJobErrorBody](amazon_comprehend/errors/describe_key_phrases_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeKeyPhrasesDetectionJobErrorBody](amazon_comprehend/errors/describe_key_phrases_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_pii_entities_detection_job(x_amz_target: XAmzTargetDescribePiiEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePiiEntitiesDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the properties associated with a PII entities detection job. For example, you can use this operation to get the job status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_pii_entities_detection_job(
    XAmzTargetDescribePiiEntitiesDetectionJob.COMPREHEND_20171127_DESCRIBE_PII_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePiiEntitiesDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_pii_entities_detection_job(
    XAmzTargetDescribePiiEntitiesDetectionJob.COMPREHEND_20171127_DESCRIBE_PII_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePiiEntitiesDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePiiEntitiesDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_describe_pii_entities_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribePiiEntitiesDetectionJobErrorBody](amazon_comprehend/errors/describe_pii_entities_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePiiEntitiesDetectionJobErrorBody](amazon_comprehend/errors/describe_pii_entities_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_resource_policy(x_amz_target: XAmzTargetDescribeResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of a resource-based policy that is attached to a custom model, including the JSON body of the policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_resource_policy(
    XAmzTargetDescribeResourcePolicy.COMPREHEND_20171127_DESCRIBE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_resource_policy(
    XAmzTargetDescribeResourcePolicy.COMPREHEND_20171127_DESCRIBE_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeResourcePolicyOrStr](amazon_comprehend/models/enums/x_amz_target_describe_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeResourcePolicyErrorBody](amazon_comprehend/errors/describe_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeResourcePolicyErrorBody](amazon_comprehend/errors/describe_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_sentiment_detection_job(x_amz_target: XAmzTargetDescribeSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSentimentDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the properties associated with a sentiment detection job. Use this operation to get the status of a detection job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_sentiment_detection_job(
    XAmzTargetDescribeSentimentDetectionJob.COMPREHEND_20171127_DESCRIBE_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSentimentDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_sentiment_detection_job(
    XAmzTargetDescribeSentimentDetectionJob.COMPREHEND_20171127_DESCRIBE_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSentimentDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeSentimentDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_describe_sentiment_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeSentimentDetectionJobErrorBody](amazon_comprehend/errors/describe_sentiment_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSentimentDetectionJobErrorBody](amazon_comprehend/errors/describe_sentiment_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_targeted_sentiment_detection_job(x_amz_target: XAmzTargetDescribeTargetedSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTargetedSentimentDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the properties associated with a targeted sentiment detection job. Use this operation to get the status of the job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_targeted_sentiment_detection_job(
    XAmzTargetDescribeTargetedSentimentDetectionJob.COMPREHEND_20171127_DESCRIBE_TARGETED_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTargetedSentimentDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_targeted_sentiment_detection_job(
    XAmzTargetDescribeTargetedSentimentDetectionJob.COMPREHEND_20171127_DESCRIBE_TARGETED_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTargetedSentimentDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTargetedSentimentDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_describe_targeted_sentiment_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeTargetedSentimentDetectionJobErrorBody](amazon_comprehend/errors/describe_targeted_sentiment_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTargetedSentimentDetectionJobErrorBody](amazon_comprehend/errors/describe_targeted_sentiment_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_topics_detection_job(x_amz_target: XAmzTargetDescribeTopicsDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTopicsDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the properties associated with a topic detection job. Use this operation to get the status of a detection job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.describe_topics_detection_job(
    XAmzTargetDescribeTopicsDetectionJob.COMPREHEND_20171127_DESCRIBE_TOPICS_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTopicsDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.describe_topics_detection_job(
    XAmzTargetDescribeTopicsDetectionJob.COMPREHEND_20171127_DESCRIBE_TOPICS_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTopicsDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTopicsDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_describe_topics_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DescribeTopicsDetectionJobErrorBody](amazon_comprehend/errors/describe_topics_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTopicsDetectionJobErrorBody](amazon_comprehend/errors/describe_topics_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_dominant_language(x_amz_target: XAmzTargetDetectDominantLanguageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectDominantLanguageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Determines the dominant language of the input text. For a list of languages that Amazon Comprehend can detect, see Amazon Comprehend Supported Languages.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.detect_dominant_language(
    XAmzTargetDetectDominantLanguage.COMPREHEND_20171127_DETECT_DOMINANT_LANGUAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectDominantLanguageErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.detect_dominant_language(
    XAmzTargetDetectDominantLanguage.COMPREHEND_20171127_DETECT_DOMINANT_LANGUAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectDominantLanguageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectDominantLanguageOrStr](amazon_comprehend/models/enums/x_amz_target_detect_dominant_language.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectDominantLanguageErrorBody](amazon_comprehend/errors/detect_dominant_language_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectDominantLanguageErrorBody](amazon_comprehend/errors/detect_dominant_language_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_entities(x_amz_target: XAmzTargetDetectEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectEntitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detects named entities in input text when you use the pre-trained model. Detects custom entities if you have a custom entity recognition model. When detecting named entities using the pre-trained model, use plain text as the input. For more information about named entities, see Entities in the Comprehend Developer Guide. When you use a custom entity recognition model, you can input plain text or you can upload a single-page input document (text, PDF, Word, or image). If the system detects errors while processing a page in the input document, the API response includes an entry in Errors for each error. If the system detects a document-level error in your input document, the API returns an InvalidRequestException error response. For details about this exception, see Errors in semi-structured documents in the Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.detect_entities(
    XAmzTargetDetectEntities.COMPREHEND_20171127_DETECT_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectEntitiesErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.detect_entities(
    XAmzTargetDetectEntities.COMPREHEND_20171127_DETECT_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectEntitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectEntitiesOrStr](amazon_comprehend/models/enums/x_amz_target_detect_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectEntitiesErrorBody](amazon_comprehend/errors/detect_entities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectEntitiesErrorBody](amazon_comprehend/errors/detect_entities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_key_phrases(x_amz_target: XAmzTargetDetectKeyPhrasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectKeyPhrasesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detects the key noun phrases found in the text.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.detect_key_phrases(
    XAmzTargetDetectKeyPhrases.COMPREHEND_20171127_DETECT_KEY_PHRASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectKeyPhrasesErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.detect_key_phrases(
    XAmzTargetDetectKeyPhrases.COMPREHEND_20171127_DETECT_KEY_PHRASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectKeyPhrasesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectKeyPhrasesOrStr](amazon_comprehend/models/enums/x_amz_target_detect_key_phrases.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectKeyPhrasesErrorBody](amazon_comprehend/errors/detect_key_phrases_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectKeyPhrasesErrorBody](amazon_comprehend/errors/detect_key_phrases_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_pii_entities(x_amz_target: XAmzTargetDetectPiiEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectPiiEntitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects the input text for entities that contain personally identifiable information (PII) and returns information about them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.detect_pii_entities(
    XAmzTargetDetectPiiEntities.COMPREHEND_20171127_DETECT_PII_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectPiiEntitiesErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.detect_pii_entities(
    XAmzTargetDetectPiiEntities.COMPREHEND_20171127_DETECT_PII_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectPiiEntitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectPiiEntitiesOrStr](amazon_comprehend/models/enums/x_amz_target_detect_pii_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectPiiEntitiesErrorBody](amazon_comprehend/errors/detect_pii_entities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectPiiEntitiesErrorBody](amazon_comprehend/errors/detect_pii_entities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_sentiment(x_amz_target: XAmzTargetDetectSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects text and returns an inference of the prevailing sentiment (POSITIVE, NEUTRAL, MIXED, or NEGATIVE).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.detect_sentiment(
    XAmzTargetDetectSentiment.COMPREHEND_20171127_DETECT_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectSentimentErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.detect_sentiment(
    XAmzTargetDetectSentiment.COMPREHEND_20171127_DETECT_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectSentimentOrStr](amazon_comprehend/models/enums/x_amz_target_detect_sentiment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectSentimentErrorBody](amazon_comprehend/errors/detect_sentiment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectSentimentErrorBody](amazon_comprehend/errors/detect_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_syntax(x_amz_target: XAmzTargetDetectSyntaxOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectSyntaxErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects text for syntax and the part of speech of words in the document. For more information, see Syntax in the Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.detect_syntax(
    XAmzTargetDetectSyntax.COMPREHEND_20171127_DETECT_SYNTAX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectSyntaxErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.detect_syntax(
    XAmzTargetDetectSyntax.COMPREHEND_20171127_DETECT_SYNTAX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectSyntaxErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectSyntaxOrStr](amazon_comprehend/models/enums/x_amz_target_detect_syntax.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectSyntaxErrorBody](amazon_comprehend/errors/detect_syntax_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectSyntaxErrorBody](amazon_comprehend/errors/detect_syntax_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_targeted_sentiment(x_amz_target: XAmzTargetDetectTargetedSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectTargetedSentimentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects the input text and returns a sentiment analysis for each entity identified in the text. For more information about targeted sentiment, see Targeted sentiment in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.detect_targeted_sentiment(
    XAmzTargetDetectTargetedSentiment.COMPREHEND_20171127_DETECT_TARGETED_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectTargetedSentimentErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.detect_targeted_sentiment(
    XAmzTargetDetectTargetedSentiment.COMPREHEND_20171127_DETECT_TARGETED_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectTargetedSentimentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectTargetedSentimentOrStr](amazon_comprehend/models/enums/x_amz_target_detect_targeted_sentiment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectTargetedSentimentErrorBody](amazon_comprehend/errors/detect_targeted_sentiment_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectTargetedSentimentErrorBody](amazon_comprehend/errors/detect_targeted_sentiment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_model(x_amz_target: XAmzTargetImportModelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ImportModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new custom model that replicates a source custom model that you import. The source model can be in your Amazon Web Services account or another one. If the source model is in another Amazon Web Services account, then it must have a resource-based policy that authorizes you to import it. The source model must be in the same Amazon Web Services Region that you're using when you import. You can't import a model that's in a different Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.import_model(XAmzTargetImportModel.COMPREHEND_20171127_IMPORT_MODEL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportModelErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.import_model(
    XAmzTargetImportModel.COMPREHEND_20171127_IMPORT_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetImportModelOrStr](amazon_comprehend/models/enums/x_amz_target_import_model.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ImportModelErrorBody](amazon_comprehend/errors/import_model_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ImportModelErrorBody](amazon_comprehend/errors/import_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_datasets(x_amz_target: XAmzTargetListDatasetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDatasetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the datasets that you have configured in this Region. For more information about datasets, see Flywheel overview in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_datasets(
    XAmzTargetListDatasets.COMPREHEND_20171127_LIST_DATASETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatasetsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_datasets(
    XAmzTargetListDatasets.COMPREHEND_20171127_LIST_DATASETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatasetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDatasetsOrStr](amazon_comprehend/models/enums/x_amz_target_list_datasets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListDatasetsErrorBody](amazon_comprehend/errors/list_datasets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDatasetsErrorBody](amazon_comprehend/errors/list_datasets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_document_classification_jobs(x_amz_target: XAmzTargetListDocumentClassificationJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDocumentClassificationJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the documentation classification jobs that you have submitted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_document_classification_jobs(
    XAmzTargetListDocumentClassificationJobs.COMPREHEND_20171127_LIST_DOCUMENT_CLASSIFICATION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDocumentClassificationJobsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_document_classification_jobs(
    XAmzTargetListDocumentClassificationJobs.COMPREHEND_20171127_LIST_DOCUMENT_CLASSIFICATION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDocumentClassificationJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDocumentClassificationJobsOrStr](amazon_comprehend/models/enums/x_amz_target_list_document_classification_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListDocumentClassificationJobsErrorBody](amazon_comprehend/errors/list_document_classification_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDocumentClassificationJobsErrorBody](amazon_comprehend/errors/list_document_classification_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_document_classifier_summaries(x_amz_target: XAmzTargetListDocumentClassifierSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDocumentClassifierSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of summaries of the document classifiers that you have created

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_document_classifier_summaries(
    XAmzTargetListDocumentClassifierSummaries.COMPREHEND_20171127_LIST_DOCUMENT_CLASSIFIER_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDocumentClassifierSummariesErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_document_classifier_summaries(
    XAmzTargetListDocumentClassifierSummaries.COMPREHEND_20171127_LIST_DOCUMENT_CLASSIFIER_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDocumentClassifierSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDocumentClassifierSummariesOrStr](amazon_comprehend/models/enums/x_amz_target_list_document_classifier_summaries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListDocumentClassifierSummariesErrorBody](amazon_comprehend/errors/list_document_classifier_summaries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDocumentClassifierSummariesErrorBody](amazon_comprehend/errors/list_document_classifier_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_document_classifiers(x_amz_target: XAmzTargetListDocumentClassifiersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDocumentClassifiersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the document classifiers that you have created.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_document_classifiers(
    XAmzTargetListDocumentClassifiers.COMPREHEND_20171127_LIST_DOCUMENT_CLASSIFIERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDocumentClassifiersErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_document_classifiers(
    XAmzTargetListDocumentClassifiers.COMPREHEND_20171127_LIST_DOCUMENT_CLASSIFIERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDocumentClassifiersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDocumentClassifiersOrStr](amazon_comprehend/models/enums/x_amz_target_list_document_classifiers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListDocumentClassifiersErrorBody](amazon_comprehend/errors/list_document_classifiers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDocumentClassifiersErrorBody](amazon_comprehend/errors/list_document_classifiers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_dominant_language_detection_jobs(x_amz_target: XAmzTargetListDominantLanguageDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDominantLanguageDetectionJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the dominant language detection jobs that you have submitted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_dominant_language_detection_jobs(
    XAmzTargetListDominantLanguageDetectionJobs.COMPREHEND_20171127_LIST_DOMINANT_LANGUAGE_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDominantLanguageDetectionJobsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_dominant_language_detection_jobs(
    XAmzTargetListDominantLanguageDetectionJobs.COMPREHEND_20171127_LIST_DOMINANT_LANGUAGE_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDominantLanguageDetectionJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDominantLanguageDetectionJobsOrStr](amazon_comprehend/models/enums/x_amz_target_list_dominant_language_detection_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListDominantLanguageDetectionJobsErrorBody](amazon_comprehend/errors/list_dominant_language_detection_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDominantLanguageDetectionJobsErrorBody](amazon_comprehend/errors/list_dominant_language_detection_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_endpoints(x_amz_target: XAmzTargetListEndpointsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEndpointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of all existing endpoints that you've created. For information about endpoints, see Managing endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_endpoints(
    XAmzTargetListEndpoints.COMPREHEND_20171127_LIST_ENDPOINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEndpointsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_endpoints(
    XAmzTargetListEndpoints.COMPREHEND_20171127_LIST_ENDPOINTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEndpointsOrStr](amazon_comprehend/models/enums/x_amz_target_list_endpoints.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListEndpointsErrorBody](amazon_comprehend/errors/list_endpoints_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEndpointsErrorBody](amazon_comprehend/errors/list_endpoints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_entities_detection_jobs(x_amz_target: XAmzTargetListEntitiesDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEntitiesDetectionJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the entity detection jobs that you have submitted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_entities_detection_jobs(
    XAmzTargetListEntitiesDetectionJobs.COMPREHEND_20171127_LIST_ENTITIES_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntitiesDetectionJobsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_entities_detection_jobs(
    XAmzTargetListEntitiesDetectionJobs.COMPREHEND_20171127_LIST_ENTITIES_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntitiesDetectionJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEntitiesDetectionJobsOrStr](amazon_comprehend/models/enums/x_amz_target_list_entities_detection_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListEntitiesDetectionJobsErrorBody](amazon_comprehend/errors/list_entities_detection_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEntitiesDetectionJobsErrorBody](amazon_comprehend/errors/list_entities_detection_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_entity_recognizer_summaries(x_amz_target: XAmzTargetListEntityRecognizerSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEntityRecognizerSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of summaries for the entity recognizers that you have created.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_entity_recognizer_summaries(
    XAmzTargetListEntityRecognizerSummaries.COMPREHEND_20171127_LIST_ENTITY_RECOGNIZER_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntityRecognizerSummariesErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_entity_recognizer_summaries(
    XAmzTargetListEntityRecognizerSummaries.COMPREHEND_20171127_LIST_ENTITY_RECOGNIZER_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntityRecognizerSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEntityRecognizerSummariesOrStr](amazon_comprehend/models/enums/x_amz_target_list_entity_recognizer_summaries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListEntityRecognizerSummariesErrorBody](amazon_comprehend/errors/list_entity_recognizer_summaries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEntityRecognizerSummariesErrorBody](amazon_comprehend/errors/list_entity_recognizer_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_entity_recognizers(x_amz_target: XAmzTargetListEntityRecognizersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEntityRecognizersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the properties of all entity recognizers that you created, including recognizers currently in training. Allows you to filter the list of recognizers based on criteria such as status and submission time. This call returns up to 500 entity recognizers in the list, with a default number of 100 recognizers in the list. The results of this list are not in any particular order. Please get the list and sort locally if needed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_entity_recognizers(
    XAmzTargetListEntityRecognizers.COMPREHEND_20171127_LIST_ENTITY_RECOGNIZERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntityRecognizersErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_entity_recognizers(
    XAmzTargetListEntityRecognizers.COMPREHEND_20171127_LIST_ENTITY_RECOGNIZERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntityRecognizersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEntityRecognizersOrStr](amazon_comprehend/models/enums/x_amz_target_list_entity_recognizers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListEntityRecognizersErrorBody](amazon_comprehend/errors/list_entity_recognizers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEntityRecognizersErrorBody](amazon_comprehend/errors/list_entity_recognizers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_events_detection_jobs(x_amz_target: XAmzTargetListEventsDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEventsDetectionJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the events detection jobs that you have submitted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_events_detection_jobs(
    XAmzTargetListEventsDetectionJobs.COMPREHEND_20171127_LIST_EVENTS_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventsDetectionJobsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_events_detection_jobs(
    XAmzTargetListEventsDetectionJobs.COMPREHEND_20171127_LIST_EVENTS_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventsDetectionJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEventsDetectionJobsOrStr](amazon_comprehend/models/enums/x_amz_target_list_events_detection_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListEventsDetectionJobsErrorBody](amazon_comprehend/errors/list_events_detection_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEventsDetectionJobsErrorBody](amazon_comprehend/errors/list_events_detection_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_flywheel_iteration_history(x_amz_target: XAmzTargetListFlywheelIterationHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFlywheelIterationHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Information about the history of a flywheel iteration. For more information about flywheels, see Flywheel overview in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_flywheel_iteration_history(
    XAmzTargetListFlywheelIterationHistory.COMPREHEND_20171127_LIST_FLYWHEEL_ITERATION_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFlywheelIterationHistoryErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_flywheel_iteration_history(
    XAmzTargetListFlywheelIterationHistory.COMPREHEND_20171127_LIST_FLYWHEEL_ITERATION_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFlywheelIterationHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFlywheelIterationHistoryOrStr](amazon_comprehend/models/enums/x_amz_target_list_flywheel_iteration_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListFlywheelIterationHistoryErrorBody](amazon_comprehend/errors/list_flywheel_iteration_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFlywheelIterationHistoryErrorBody](amazon_comprehend/errors/list_flywheel_iteration_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_flywheels(x_amz_target: XAmzTargetListFlywheelsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFlywheelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the flywheels that you have created.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_flywheels(
    XAmzTargetListFlywheels.COMPREHEND_20171127_LIST_FLYWHEELS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFlywheelsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_flywheels(
    XAmzTargetListFlywheels.COMPREHEND_20171127_LIST_FLYWHEELS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFlywheelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFlywheelsOrStr](amazon_comprehend/models/enums/x_amz_target_list_flywheels.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListFlywheelsErrorBody](amazon_comprehend/errors/list_flywheels_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFlywheelsErrorBody](amazon_comprehend/errors/list_flywheels_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_key_phrases_detection_jobs(x_amz_target: XAmzTargetListKeyPhrasesDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListKeyPhrasesDetectionJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of key phrase detection jobs that you have submitted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_key_phrases_detection_jobs(
    XAmzTargetListKeyPhrasesDetectionJobs.COMPREHEND_20171127_LIST_KEY_PHRASES_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeyPhrasesDetectionJobsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_key_phrases_detection_jobs(
    XAmzTargetListKeyPhrasesDetectionJobs.COMPREHEND_20171127_LIST_KEY_PHRASES_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeyPhrasesDetectionJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListKeyPhrasesDetectionJobsOrStr](amazon_comprehend/models/enums/x_amz_target_list_key_phrases_detection_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListKeyPhrasesDetectionJobsErrorBody](amazon_comprehend/errors/list_key_phrases_detection_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListKeyPhrasesDetectionJobsErrorBody](amazon_comprehend/errors/list_key_phrases_detection_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pii_entities_detection_jobs(x_amz_target: XAmzTargetListPiiEntitiesDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPiiEntitiesDetectionJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the PII entity detection jobs that you have submitted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_pii_entities_detection_jobs(
    XAmzTargetListPiiEntitiesDetectionJobs.COMPREHEND_20171127_LIST_PII_ENTITIES_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPiiEntitiesDetectionJobsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_pii_entities_detection_jobs(
    XAmzTargetListPiiEntitiesDetectionJobs.COMPREHEND_20171127_LIST_PII_ENTITIES_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPiiEntitiesDetectionJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPiiEntitiesDetectionJobsOrStr](amazon_comprehend/models/enums/x_amz_target_list_pii_entities_detection_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListPiiEntitiesDetectionJobsErrorBody](amazon_comprehend/errors/list_pii_entities_detection_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPiiEntitiesDetectionJobsErrorBody](amazon_comprehend/errors/list_pii_entities_detection_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sentiment_detection_jobs(x_amz_target: XAmzTargetListSentimentDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSentimentDetectionJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of sentiment detection jobs that you have submitted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_sentiment_detection_jobs(
    XAmzTargetListSentimentDetectionJobs.COMPREHEND_20171127_LIST_SENTIMENT_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSentimentDetectionJobsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_sentiment_detection_jobs(
    XAmzTargetListSentimentDetectionJobs.COMPREHEND_20171127_LIST_SENTIMENT_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSentimentDetectionJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSentimentDetectionJobsOrStr](amazon_comprehend/models/enums/x_amz_target_list_sentiment_detection_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListSentimentDetectionJobsErrorBody](amazon_comprehend/errors/list_sentiment_detection_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSentimentDetectionJobsErrorBody](amazon_comprehend/errors/list_sentiment_detection_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags associated with a given Amazon Comprehend resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.COMPREHEND_20171127_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.COMPREHEND_20171127_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_comprehend/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_comprehend/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_comprehend/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_targeted_sentiment_detection_jobs(x_amz_target: XAmzTargetListTargetedSentimentDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTargetedSentimentDetectionJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of targeted sentiment detection jobs that you have submitted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_targeted_sentiment_detection_jobs(
    XAmzTargetListTargetedSentimentDetectionJobs.COMPREHEND_20171127_LIST_TARGETED_SENTIMENT_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetedSentimentDetectionJobsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_targeted_sentiment_detection_jobs(
    XAmzTargetListTargetedSentimentDetectionJobs.COMPREHEND_20171127_LIST_TARGETED_SENTIMENT_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetedSentimentDetectionJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTargetedSentimentDetectionJobsOrStr](amazon_comprehend/models/enums/x_amz_target_list_targeted_sentiment_detection_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListTargetedSentimentDetectionJobsErrorBody](amazon_comprehend/errors/list_targeted_sentiment_detection_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTargetedSentimentDetectionJobsErrorBody](amazon_comprehend/errors/list_targeted_sentiment_detection_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_topics_detection_jobs(x_amz_target: XAmzTargetListTopicsDetectionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTopicsDetectionJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the topic detection jobs that you have submitted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.list_topics_detection_jobs(
    XAmzTargetListTopicsDetectionJobs.COMPREHEND_20171127_LIST_TOPICS_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTopicsDetectionJobsErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.list_topics_detection_jobs(
    XAmzTargetListTopicsDetectionJobs.COMPREHEND_20171127_LIST_TOPICS_DETECTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTopicsDetectionJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTopicsDetectionJobsOrStr](amazon_comprehend/models/enums/x_amz_target_list_topics_detection_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ListTopicsDetectionJobsErrorBody](amazon_comprehend/errors/list_topics_detection_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTopicsDetectionJobsErrorBody](amazon_comprehend/errors/list_topics_detection_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_policy(x_amz_target: XAmzTargetPutResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a resource-based policy to a custom model. You can use this policy to authorize an entity in another Amazon Web Services account to import the custom model, which replicates it in Amazon Comprehend in their account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.put_resource_policy(
    XAmzTargetPutResourcePolicy.COMPREHEND_20171127_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.put_resource_policy(
    XAmzTargetPutResourcePolicy.COMPREHEND_20171127_PUT_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutResourcePolicyOrStr](amazon_comprehend/models/enums/x_amz_target_put_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [PutResourcePolicyErrorBody](amazon_comprehend/errors/put_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutResourcePolicyErrorBody](amazon_comprehend/errors/put_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_document_classification_job(x_amz_target: XAmzTargetStartDocumentClassificationJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartDocumentClassificationJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous document classification job using a custom classification model. Use the DescribeDocumentClassificationJob operation to track the progress of the job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.start_document_classification_job(
    XAmzTargetStartDocumentClassificationJob.COMPREHEND_20171127_START_DOCUMENT_CLASSIFICATION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDocumentClassificationJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.start_document_classification_job(
    XAmzTargetStartDocumentClassificationJob.COMPREHEND_20171127_START_DOCUMENT_CLASSIFICATION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDocumentClassificationJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartDocumentClassificationJobOrStr](amazon_comprehend/models/enums/x_amz_target_start_document_classification_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StartDocumentClassificationJobErrorBody](amazon_comprehend/errors/start_document_classification_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartDocumentClassificationJobErrorBody](amazon_comprehend/errors/start_document_classification_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_dominant_language_detection_job(x_amz_target: XAmzTargetStartDominantLanguageDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartDominantLanguageDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous dominant language detection job for a collection of documents. Use the operation to track the status of a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.start_dominant_language_detection_job(
    XAmzTargetStartDominantLanguageDetectionJob.COMPREHEND_20171127_START_DOMINANT_LANGUAGE_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDominantLanguageDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.start_dominant_language_detection_job(
    XAmzTargetStartDominantLanguageDetectionJob.COMPREHEND_20171127_START_DOMINANT_LANGUAGE_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDominantLanguageDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartDominantLanguageDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_start_dominant_language_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StartDominantLanguageDetectionJobErrorBody](amazon_comprehend/errors/start_dominant_language_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartDominantLanguageDetectionJobErrorBody](amazon_comprehend/errors/start_dominant_language_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_entities_detection_job(x_amz_target: XAmzTargetStartEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartEntitiesDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous entity detection job for a collection of documents. Use the operation to track the status of a job. This API can be used for either standard entity detection or custom entity recognition. In order to be used for custom entity recognition, the optional EntityRecognizerArn must be used in order to provide access to the recognizer being used to detect the custom entity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.start_entities_detection_job(
    XAmzTargetStartEntitiesDetectionJob.COMPREHEND_20171127_START_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartEntitiesDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.start_entities_detection_job(
    XAmzTargetStartEntitiesDetectionJob.COMPREHEND_20171127_START_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartEntitiesDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartEntitiesDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_start_entities_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StartEntitiesDetectionJobErrorBody](amazon_comprehend/errors/start_entities_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartEntitiesDetectionJobErrorBody](amazon_comprehend/errors/start_entities_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_events_detection_job(x_amz_target: XAmzTargetStartEventsDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartEventsDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous event detection job for a collection of documents.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.start_events_detection_job(
    XAmzTargetStartEventsDetectionJob.COMPREHEND_20171127_START_EVENTS_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartEventsDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.start_events_detection_job(
    XAmzTargetStartEventsDetectionJob.COMPREHEND_20171127_START_EVENTS_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartEventsDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartEventsDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_start_events_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StartEventsDetectionJobErrorBody](amazon_comprehend/errors/start_events_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartEventsDetectionJobErrorBody](amazon_comprehend/errors/start_events_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_flywheel_iteration(x_amz_target: XAmzTargetStartFlywheelIterationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartFlywheelIterationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Start the flywheel iteration.This operation uses any new datasets to train a new model version. For more information about flywheels, see Flywheel overview in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.start_flywheel_iteration(
    XAmzTargetStartFlywheelIteration.COMPREHEND_20171127_START_FLYWHEEL_ITERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartFlywheelIterationErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.start_flywheel_iteration(
    XAmzTargetStartFlywheelIteration.COMPREHEND_20171127_START_FLYWHEEL_ITERATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartFlywheelIterationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartFlywheelIterationOrStr](amazon_comprehend/models/enums/x_amz_target_start_flywheel_iteration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StartFlywheelIterationErrorBody](amazon_comprehend/errors/start_flywheel_iteration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartFlywheelIterationErrorBody](amazon_comprehend/errors/start_flywheel_iteration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_key_phrases_detection_job(x_amz_target: XAmzTargetStartKeyPhrasesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartKeyPhrasesDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous key phrase detection job for a collection of documents. Use the operation to track the status of a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.start_key_phrases_detection_job(
    XAmzTargetStartKeyPhrasesDetectionJob.COMPREHEND_20171127_START_KEY_PHRASES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartKeyPhrasesDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.start_key_phrases_detection_job(
    XAmzTargetStartKeyPhrasesDetectionJob.COMPREHEND_20171127_START_KEY_PHRASES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartKeyPhrasesDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartKeyPhrasesDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_start_key_phrases_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StartKeyPhrasesDetectionJobErrorBody](amazon_comprehend/errors/start_key_phrases_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartKeyPhrasesDetectionJobErrorBody](amazon_comprehend/errors/start_key_phrases_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_pii_entities_detection_job(x_amz_target: XAmzTargetStartPiiEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartPiiEntitiesDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous PII entity detection job for a collection of documents.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.start_pii_entities_detection_job(
    XAmzTargetStartPiiEntitiesDetectionJob.COMPREHEND_20171127_START_PII_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartPiiEntitiesDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.start_pii_entities_detection_job(
    XAmzTargetStartPiiEntitiesDetectionJob.COMPREHEND_20171127_START_PII_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartPiiEntitiesDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartPiiEntitiesDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_start_pii_entities_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StartPiiEntitiesDetectionJobErrorBody](amazon_comprehend/errors/start_pii_entities_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartPiiEntitiesDetectionJobErrorBody](amazon_comprehend/errors/start_pii_entities_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_sentiment_detection_job(x_amz_target: XAmzTargetStartSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartSentimentDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous sentiment detection job for a collection of documents. Use the operation to track the status of a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.start_sentiment_detection_job(
    XAmzTargetStartSentimentDetectionJob.COMPREHEND_20171127_START_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartSentimentDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.start_sentiment_detection_job(
    XAmzTargetStartSentimentDetectionJob.COMPREHEND_20171127_START_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartSentimentDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartSentimentDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_start_sentiment_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StartSentimentDetectionJobErrorBody](amazon_comprehend/errors/start_sentiment_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartSentimentDetectionJobErrorBody](amazon_comprehend/errors/start_sentiment_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_targeted_sentiment_detection_job(x_amz_target: XAmzTargetStartTargetedSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartTargetedSentimentDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous targeted sentiment detection job for a collection of documents. Use the DescribeTargetedSentimentDetectionJob operation to track the status of a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.start_targeted_sentiment_detection_job(
    XAmzTargetStartTargetedSentimentDetectionJob.COMPREHEND_20171127_START_TARGETED_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTargetedSentimentDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.start_targeted_sentiment_detection_job(
    XAmzTargetStartTargetedSentimentDetectionJob.COMPREHEND_20171127_START_TARGETED_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTargetedSentimentDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartTargetedSentimentDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_start_targeted_sentiment_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StartTargetedSentimentDetectionJobErrorBody](amazon_comprehend/errors/start_targeted_sentiment_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartTargetedSentimentDetectionJobErrorBody](amazon_comprehend/errors/start_targeted_sentiment_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_topics_detection_job(x_amz_target: XAmzTargetStartTopicsDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartTopicsDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an asynchronous topic detection job. Use the DescribeTopicDetectionJob operation to track the status of a job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.start_topics_detection_job(
    XAmzTargetStartTopicsDetectionJob.COMPREHEND_20171127_START_TOPICS_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTopicsDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.start_topics_detection_job(
    XAmzTargetStartTopicsDetectionJob.COMPREHEND_20171127_START_TOPICS_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTopicsDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartTopicsDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_start_topics_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StartTopicsDetectionJobErrorBody](amazon_comprehend/errors/start_topics_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartTopicsDetectionJobErrorBody](amazon_comprehend/errors/start_topics_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_dominant_language_detection_job(x_amz_target: XAmzTargetStopDominantLanguageDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopDominantLanguageDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a dominant language detection job in progress. If the job state is IN_PROGRESS the job is marked for termination and put into the STOP_REQUESTED state. If the job completes before it can be stopped, it is put into the COMPLETED state; otherwise the job is stopped and put into the STOPPED state. If the job is in the COMPLETED or FAILED state when you call the StopDominantLanguageDetectionJob operation, the operation returns a 400 Internal Request Exception. When a job is stopped, any documents already processed are written to the output location.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.stop_dominant_language_detection_job(
    XAmzTargetStopDominantLanguageDetectionJob.COMPREHEND_20171127_STOP_DOMINANT_LANGUAGE_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDominantLanguageDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.stop_dominant_language_detection_job(
    XAmzTargetStopDominantLanguageDetectionJob.COMPREHEND_20171127_STOP_DOMINANT_LANGUAGE_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDominantLanguageDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopDominantLanguageDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_stop_dominant_language_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StopDominantLanguageDetectionJobErrorBody](amazon_comprehend/errors/stop_dominant_language_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopDominantLanguageDetectionJobErrorBody](amazon_comprehend/errors/stop_dominant_language_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_entities_detection_job(x_amz_target: XAmzTargetStopEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopEntitiesDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an entities detection job in progress. If the job state is IN_PROGRESS the job is marked for termination and put into the STOP_REQUESTED state. If the job completes before it can be stopped, it is put into the COMPLETED state; otherwise the job is stopped and put into the STOPPED state. If the job is in the COMPLETED or FAILED state when you call the StopDominantLanguageDetectionJob operation, the operation returns a 400 Internal Request Exception. When a job is stopped, any documents already processed are written to the output location.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.stop_entities_detection_job(
    XAmzTargetStopEntitiesDetectionJob.COMPREHEND_20171127_STOP_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopEntitiesDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.stop_entities_detection_job(
    XAmzTargetStopEntitiesDetectionJob.COMPREHEND_20171127_STOP_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopEntitiesDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopEntitiesDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_stop_entities_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StopEntitiesDetectionJobErrorBody](amazon_comprehend/errors/stop_entities_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopEntitiesDetectionJobErrorBody](amazon_comprehend/errors/stop_entities_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_events_detection_job(x_amz_target: XAmzTargetStopEventsDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopEventsDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an events detection job in progress.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.stop_events_detection_job(
    XAmzTargetStopEventsDetectionJob.COMPREHEND_20171127_STOP_EVENTS_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopEventsDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.stop_events_detection_job(
    XAmzTargetStopEventsDetectionJob.COMPREHEND_20171127_STOP_EVENTS_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopEventsDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopEventsDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_stop_events_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StopEventsDetectionJobErrorBody](amazon_comprehend/errors/stop_events_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopEventsDetectionJobErrorBody](amazon_comprehend/errors/stop_events_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_key_phrases_detection_job(x_amz_target: XAmzTargetStopKeyPhrasesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopKeyPhrasesDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a key phrases detection job in progress. If the job state is IN_PROGRESS the job is marked for termination and put into the STOP_REQUESTED state. If the job completes before it can be stopped, it is put into the COMPLETED state; otherwise the job is stopped and put into the STOPPED state. If the job is in the COMPLETED or FAILED state when you call the StopDominantLanguageDetectionJob operation, the operation returns a 400 Internal Request Exception. When a job is stopped, any documents already processed are written to the output location.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.stop_key_phrases_detection_job(
    XAmzTargetStopKeyPhrasesDetectionJob.COMPREHEND_20171127_STOP_KEY_PHRASES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopKeyPhrasesDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.stop_key_phrases_detection_job(
    XAmzTargetStopKeyPhrasesDetectionJob.COMPREHEND_20171127_STOP_KEY_PHRASES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopKeyPhrasesDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopKeyPhrasesDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_stop_key_phrases_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StopKeyPhrasesDetectionJobErrorBody](amazon_comprehend/errors/stop_key_phrases_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopKeyPhrasesDetectionJobErrorBody](amazon_comprehend/errors/stop_key_phrases_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_pii_entities_detection_job(x_amz_target: XAmzTargetStopPiiEntitiesDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopPiiEntitiesDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a PII entities detection job in progress.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.stop_pii_entities_detection_job(
    XAmzTargetStopPiiEntitiesDetectionJob.COMPREHEND_20171127_STOP_PII_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopPiiEntitiesDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.stop_pii_entities_detection_job(
    XAmzTargetStopPiiEntitiesDetectionJob.COMPREHEND_20171127_STOP_PII_ENTITIES_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopPiiEntitiesDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopPiiEntitiesDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_stop_pii_entities_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StopPiiEntitiesDetectionJobErrorBody](amazon_comprehend/errors/stop_pii_entities_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopPiiEntitiesDetectionJobErrorBody](amazon_comprehend/errors/stop_pii_entities_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_sentiment_detection_job(x_amz_target: XAmzTargetStopSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopSentimentDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a sentiment detection job in progress. If the job state is IN_PROGRESS, the job is marked for termination and put into the STOP_REQUESTED state. If the job completes before it can be stopped, it is put into the COMPLETED state; otherwise the job is be stopped and put into the STOPPED state. If the job is in the COMPLETED or FAILED state when you call the StopDominantLanguageDetectionJob operation, the operation returns a 400 Internal Request Exception. When a job is stopped, any documents already processed are written to the output location.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.stop_sentiment_detection_job(
    XAmzTargetStopSentimentDetectionJob.COMPREHEND_20171127_STOP_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopSentimentDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.stop_sentiment_detection_job(
    XAmzTargetStopSentimentDetectionJob.COMPREHEND_20171127_STOP_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopSentimentDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopSentimentDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_stop_sentiment_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StopSentimentDetectionJobErrorBody](amazon_comprehend/errors/stop_sentiment_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopSentimentDetectionJobErrorBody](amazon_comprehend/errors/stop_sentiment_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_targeted_sentiment_detection_job(x_amz_target: XAmzTargetStopTargetedSentimentDetectionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopTargetedSentimentDetectionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a targeted sentiment detection job in progress. If the job state is IN_PROGRESS, the job is marked for termination and put into the STOP_REQUESTED state. If the job completes before it can be stopped, it is put into the COMPLETED state; otherwise the job is be stopped and put into the STOPPED state. If the job is in the COMPLETED or FAILED state when you call the StopDominantLanguageDetectionJob operation, the operation returns a 400 Internal Request Exception. When a job is stopped, any documents already processed are written to the output location.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.stop_targeted_sentiment_detection_job(
    XAmzTargetStopTargetedSentimentDetectionJob.COMPREHEND_20171127_STOP_TARGETED_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopTargetedSentimentDetectionJobErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.stop_targeted_sentiment_detection_job(
    XAmzTargetStopTargetedSentimentDetectionJob.COMPREHEND_20171127_STOP_TARGETED_SENTIMENT_DETECTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopTargetedSentimentDetectionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopTargetedSentimentDetectionJobOrStr](amazon_comprehend/models/enums/x_amz_target_stop_targeted_sentiment_detection_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StopTargetedSentimentDetectionJobErrorBody](amazon_comprehend/errors/stop_targeted_sentiment_detection_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopTargetedSentimentDetectionJobErrorBody](amazon_comprehend/errors/stop_targeted_sentiment_detection_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_training_document_classifier(x_amz_target: XAmzTargetStopTrainingDocumentClassifierOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopTrainingDocumentClassifierErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a document classifier training job while in progress. If the training job state is TRAINING, the job is marked for termination and put into the STOP_REQUESTED state. If the training job completes before it can be stopped, it is put into the TRAINED; otherwise the training job is stopped and put into the STOPPED state and the service sends back an HTTP 200 response with an empty HTTP body.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.stop_training_document_classifier(
    XAmzTargetStopTrainingDocumentClassifier.COMPREHEND_20171127_STOP_TRAINING_DOCUMENT_CLASSIFIER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopTrainingDocumentClassifierErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.stop_training_document_classifier(
    XAmzTargetStopTrainingDocumentClassifier.COMPREHEND_20171127_STOP_TRAINING_DOCUMENT_CLASSIFIER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopTrainingDocumentClassifierErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopTrainingDocumentClassifierOrStr](amazon_comprehend/models/enums/x_amz_target_stop_training_document_classifier.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StopTrainingDocumentClassifierErrorBody](amazon_comprehend/errors/stop_training_document_classifier_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopTrainingDocumentClassifierErrorBody](amazon_comprehend/errors/stop_training_document_classifier_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_training_entity_recognizer(x_amz_target: XAmzTargetStopTrainingEntityRecognizerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopTrainingEntityRecognizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an entity recognizer training job while in progress. If the training job state is TRAINING, the job is marked for termination and put into the STOP_REQUESTED state. If the training job completes before it can be stopped, it is put into the TRAINED; otherwise the training job is stopped and putted into the STOPPED state and the service sends back an HTTP 200 response with an empty HTTP body.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.stop_training_entity_recognizer(
    XAmzTargetStopTrainingEntityRecognizer.COMPREHEND_20171127_STOP_TRAINING_ENTITY_RECOGNIZER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopTrainingEntityRecognizerErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.stop_training_entity_recognizer(
    XAmzTargetStopTrainingEntityRecognizer.COMPREHEND_20171127_STOP_TRAINING_ENTITY_RECOGNIZER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopTrainingEntityRecognizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopTrainingEntityRecognizerOrStr](amazon_comprehend/models/enums/x_amz_target_stop_training_entity_recognizer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [StopTrainingEntityRecognizerErrorBody](amazon_comprehend/errors/stop_training_entity_recognizer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopTrainingEntityRecognizerErrorBody](amazon_comprehend/errors/stop_training_entity_recognizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a specific tag with an Amazon Comprehend resource. A tag is a key-value pair that adds as a metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.tag_resource(XAmzTargetTagResource.COMPREHEND_20171127_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.tag_resource(
    XAmzTargetTagResource.COMPREHEND_20171127_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_comprehend/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [TagResourceErrorBody](amazon_comprehend/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_comprehend/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a specific tag associated with an Amazon Comprehend resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.untag_resource(
    XAmzTargetUntagResource.COMPREHEND_20171127_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.untag_resource(
    XAmzTargetUntagResource.COMPREHEND_20171127_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_comprehend/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_comprehend/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_comprehend/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_endpoint(x_amz_target: XAmzTargetUpdateEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates information about the specified endpoint. For information about endpoints, see Managing endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.update_endpoint(
    XAmzTargetUpdateEndpoint.COMPREHEND_20171127_UPDATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEndpointErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.update_endpoint(
    XAmzTargetUpdateEndpoint.COMPREHEND_20171127_UPDATE_ENDPOINT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateEndpointOrStr](amazon_comprehend/models/enums/x_amz_target_update_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [UpdateEndpointErrorBody](amazon_comprehend/errors/update_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateEndpointErrorBody](amazon_comprehend/errors/update_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_flywheel(x_amz_target: XAmzTargetUpdateFlywheelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFlywheelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update the configuration information for an existing flywheel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_comprehend.with_raw_response.update_flywheel(
    XAmzTargetUpdateFlywheel.COMPREHEND_20171127_UPDATE_FLYWHEEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFlywheelErrorBody
```

**Async**

```python
result = await async_client.amazon_comprehend.with_raw_response.update_flywheel(
    XAmzTargetUpdateFlywheel.COMPREHEND_20171127_UPDATE_FLYWHEEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFlywheelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFlywheelOrStr](amazon_comprehend/models/enums/x_amz_target_update_flywheel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [UpdateFlywheelErrorBody](amazon_comprehend/errors/update_flywheel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFlywheelErrorBody](amazon_comprehend/errors/update_flywheel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_comprehend/apis/operations.py)

<details>
<summary><code>def classify_document2(x_amz_target: XAmzTargetClassifyDocumentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ClassifyDocument2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a classification request to analyze a single document in real-time. ClassifyDocument supports the following model types: Custom classifier - a custom model that you have created and trained. For input, you can provide plain text, a single-page document (PDF, Word, or image), or Amazon Textract API output. For more information, see Custom classification in the Amazon Comprehend Developer Guide. Prompt safety classifier - Amazon Comprehend provides a pre-trained model for classifying input prompts for generative AI applications. For input, you provide English plain text input. For prompt safety classification, the response includes only the Classes field. For more information about prompt safety classifiers, see Prompt safety classification in the Amazon Comprehend Developer Guide. If the system detects errors while processing a page in the input document, the API response includes an Errors field that describes the errors. If the system detects a document-level error in your input document, the API returns an InvalidRequestException error response. For details about this exception, see Errors in semi-structured documents in the Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.classify_document2(
    XAmzTargetClassifyDocument.COMPREHEND_20171127_CLASSIFY_DOCUMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClassifyDocument2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.classify_document2(
    XAmzTargetClassifyDocument.COMPREHEND_20171127_CLASSIFY_DOCUMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClassifyDocument2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetClassifyDocumentOrStr](amazon_comprehend/models/enums/x_amz_target_classify_document.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ClassifyDocument2ErrorBody](amazon_comprehend/errors/classify_document2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ClassifyDocument2ErrorBody](amazon_comprehend/errors/classify_document2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def contains_pii_entities2(x_amz_target: XAmzTargetContainsPiiEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ContainsPiiEntities2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Analyzes input text for the presence of personally identifiable information (PII) and returns the labels of identified PII entity types such as name, address, bank account number, or phone number.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.contains_pii_entities2(
    XAmzTargetContainsPiiEntities.COMPREHEND_20171127_CONTAINS_PII_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ContainsPiiEntities2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.contains_pii_entities2(
    XAmzTargetContainsPiiEntities.COMPREHEND_20171127_CONTAINS_PII_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ContainsPiiEntities2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetContainsPiiEntitiesOrStr](amazon_comprehend/models/enums/x_amz_target_contains_pii_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [ContainsPiiEntities2ErrorBody](amazon_comprehend/errors/contains_pii_entities2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ContainsPiiEntities2ErrorBody](amazon_comprehend/errors/contains_pii_entities2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_dominant_language2(x_amz_target: XAmzTargetDetectDominantLanguageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectDominantLanguage2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Determines the dominant language of the input text. For a list of languages that Amazon Comprehend can detect, see Amazon Comprehend Supported Languages.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_dominant_language2(
    XAmzTargetDetectDominantLanguage.COMPREHEND_20171127_DETECT_DOMINANT_LANGUAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectDominantLanguage2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_dominant_language2(
    XAmzTargetDetectDominantLanguage.COMPREHEND_20171127_DETECT_DOMINANT_LANGUAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectDominantLanguage2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectDominantLanguageOrStr](amazon_comprehend/models/enums/x_amz_target_detect_dominant_language.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectDominantLanguage2ErrorBody](amazon_comprehend/errors/detect_dominant_language2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectDominantLanguage2ErrorBody](amazon_comprehend/errors/detect_dominant_language2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_entities2(x_amz_target: XAmzTargetDetectEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectEntities2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detects named entities in input text when you use the pre-trained model. Detects custom entities if you have a custom entity recognition model. When detecting named entities using the pre-trained model, use plain text as the input. For more information about named entities, see Entities in the Comprehend Developer Guide. When you use a custom entity recognition model, you can input plain text or you can upload a single-page input document (text, PDF, Word, or image). If the system detects errors while processing a page in the input document, the API response includes an entry in Errors for each error. If the system detects a document-level error in your input document, the API returns an InvalidRequestException error response. For details about this exception, see Errors in semi-structured documents in the Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_entities2(
    XAmzTargetDetectEntities.COMPREHEND_20171127_DETECT_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectEntities2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_entities2(
    XAmzTargetDetectEntities.COMPREHEND_20171127_DETECT_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectEntities2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectEntitiesOrStr](amazon_comprehend/models/enums/x_amz_target_detect_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectEntities2ErrorBody](amazon_comprehend/errors/detect_entities2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectEntities2ErrorBody](amazon_comprehend/errors/detect_entities2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_key_phrases2(x_amz_target: XAmzTargetDetectKeyPhrasesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectKeyPhrases2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detects the key noun phrases found in the text.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_key_phrases2(
    XAmzTargetDetectKeyPhrases.COMPREHEND_20171127_DETECT_KEY_PHRASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectKeyPhrases2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_key_phrases2(
    XAmzTargetDetectKeyPhrases.COMPREHEND_20171127_DETECT_KEY_PHRASES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectKeyPhrases2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectKeyPhrasesOrStr](amazon_comprehend/models/enums/x_amz_target_detect_key_phrases.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectKeyPhrases2ErrorBody](amazon_comprehend/errors/detect_key_phrases2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectKeyPhrases2ErrorBody](amazon_comprehend/errors/detect_key_phrases2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_pii_entities2(x_amz_target: XAmzTargetDetectPiiEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectPiiEntities2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects the input text for entities that contain personally identifiable information (PII) and returns information about them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_pii_entities2(
    XAmzTargetDetectPiiEntities.COMPREHEND_20171127_DETECT_PII_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectPiiEntities2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_pii_entities2(
    XAmzTargetDetectPiiEntities.COMPREHEND_20171127_DETECT_PII_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectPiiEntities2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectPiiEntitiesOrStr](amazon_comprehend/models/enums/x_amz_target_detect_pii_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectPiiEntities2ErrorBody](amazon_comprehend/errors/detect_pii_entities2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectPiiEntities2ErrorBody](amazon_comprehend/errors/detect_pii_entities2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_sentiment2(x_amz_target: XAmzTargetDetectSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectSentiment2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects text and returns an inference of the prevailing sentiment (POSITIVE, NEUTRAL, MIXED, or NEGATIVE).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_sentiment2(
    XAmzTargetDetectSentiment.COMPREHEND_20171127_DETECT_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectSentiment2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_sentiment2(
    XAmzTargetDetectSentiment.COMPREHEND_20171127_DETECT_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectSentiment2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectSentimentOrStr](amazon_comprehend/models/enums/x_amz_target_detect_sentiment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectSentiment2ErrorBody](amazon_comprehend/errors/detect_sentiment2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectSentiment2ErrorBody](amazon_comprehend/errors/detect_sentiment2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_syntax2(x_amz_target: XAmzTargetDetectSyntaxOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectSyntax2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects text for syntax and the part of speech of words in the document. For more information, see Syntax in the Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_syntax2(XAmzTargetDetectSyntax.COMPREHEND_20171127_DETECT_SYNTAX)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectSyntax2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_syntax2(
    XAmzTargetDetectSyntax.COMPREHEND_20171127_DETECT_SYNTAX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectSyntax2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectSyntaxOrStr](amazon_comprehend/models/enums/x_amz_target_detect_syntax.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectSyntax2ErrorBody](amazon_comprehend/errors/detect_syntax2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectSyntax2ErrorBody](amazon_comprehend/errors/detect_syntax2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_targeted_sentiment2(x_amz_target: XAmzTargetDetectTargetedSentimentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectTargetedSentiment2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inspects the input text and returns a sentiment analysis for each entity identified in the text. For more information about targeted sentiment, see Targeted sentiment in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_targeted_sentiment2(
    XAmzTargetDetectTargetedSentiment.COMPREHEND_20171127_DETECT_TARGETED_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectTargetedSentiment2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_targeted_sentiment2(
    XAmzTargetDetectTargetedSentiment.COMPREHEND_20171127_DETECT_TARGETED_SENTIMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectTargetedSentiment2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectTargetedSentimentOrStr](amazon_comprehend/models/enums/x_amz_target_detect_targeted_sentiment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectTargetedSentiment2ErrorBody](amazon_comprehend/errors/detect_targeted_sentiment2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectTargetedSentiment2ErrorBody](amazon_comprehend/errors/detect_targeted_sentiment2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detect_toxic_content(x_amz_target: XAmzTargetDetectToxicContentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetectToxicContentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Performs toxicity analysis on the list of text strings that you provide as input. The API response contains a results list that matches the size of the input list. For more information about toxicity detection, see Toxicity detection in the Amazon Comprehend Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.detect_toxic_content(
    XAmzTargetDetectToxicContent.COMPREHEND_20171127_DETECT_TOXIC_CONTENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectToxicContentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.detect_toxic_content(
    XAmzTargetDetectToxicContent.COMPREHEND_20171127_DETECT_TOXIC_CONTENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetectToxicContentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetectToxicContentOrStr](amazon_comprehend/models/enums/x_amz_target_detect_toxic_content.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_comprehend/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_comprehend/core/results.py)&#91;None, [DetectToxicContentErrorBody](amazon_comprehend/errors/detect_toxic_content_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetectToxicContentErrorBody](amazon_comprehend/errors/detect_toxic_content_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_comprehend/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_comprehend/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

