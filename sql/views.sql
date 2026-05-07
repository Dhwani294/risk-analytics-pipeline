CREATE VIEW analytics.v_churn_by_segment AS
SELECT tenure_group, COUNT(*) AS customers
FROM analytics.churn_features
GROUP BY tenure_group;
