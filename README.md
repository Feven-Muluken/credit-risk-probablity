## Credit Scoring Business Understanding

### Basel II and Model Interpretability
The Basel II Capital Accord emphasizes accurate measurement, monitoring, and management of credit risk to ensure financial stability. This requirement increases the need for interpretable and well-documented credit scoring models. Regulators and internal risk teams must understand how risk estimates are produced, making transparency, feature explainability, and traceability critical when deploying models in a financial institution.

### Proxy Default Variable Justification
The dataset does not contain an explicit default label. Therefore, a proxy variable must be engineered to approximate customer credit risk. In this project, customer engagement behavior derived from Recency, Frequency, and Monetary (RFM) metrics is used as a proxy for default risk. While this approach enables model training, it introduces business risks such as misclassification, where disengaged customers may not necessarily default and active customers may still default. These limitations must be clearly communicated to stakeholders.

### Model Complexity Trade-offs
Simple models such as Logistic Regression with Weight of Evidence (WoE) offer high interpretability, regulatory acceptance, and easier validation. However, they may sacrifice predictive performance. Complex models like Gradient Boosting provide higher accuracy and capture non-linear relationships but reduce interpretability and increase regulatory scrutiny. In regulated financial environments, a balance must be struck between performance, explainability, and compliance.
