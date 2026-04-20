"""
interview_prep/question_bank.py
A curated question bank for Data Engineering interview preparation.
Questions are categorized by type and difficulty, with company-specific tags.
Last expanded: Phase 13 (Spark + coverage gap additions)
"""

COMPANY_INTERVIEW_INTEL = {
    "anthropic": {
        "rounds": "Technical Recruiter + 2x Coding + System Design + Research Discussion",
        "focus": ["Python", "Large-scale data pipelines", "ML infrastructure", "System design"],
        "style": "Collaborative, whiteboard-style. Emphasis on reasoning over speed.",
        "glassdoor_tip": "Expect questions on designing data systems for training LLMs at scale.",
        "senior_comp": "$190k-230k | 15-20% | $450k/4yr RSU",
        "staff_comp": "$240k-280k | 20-25% | $800k+/4yr RSU"
    },
    "openai": {
        "rounds": "Recruiter Screen + 2x Coding + System Design + Culture",
        "focus": ["Python", "Distributed systems", "DataOps", "SQL at scale"],
        "style": "Fast-paced. LeetCode medium to hard. Strong focus on ML infra.",
        "glassdoor_tip": "Be ready to discuss trade-offs in real-time vs batch processing for ML features.",
        "senior_comp": "$200k-250k | 20% | $500k/4yr RSU",
        "staff_comp": "$260k-310k | 25% | $1M+/4yr RSU"
    },
    "stripe": {
        "rounds": "Phone Screen + 4x Technical (Coding + System Design) + Bar Raiser",
        "focus": ["Distributed systems", "Data reliability", "Python", "Scala"],
        "style": "Rigorous. Bar Raiser round is deliberately harder. Focus on impact and ownership.",
        "glassdoor_tip": "Stripe asks a lot about data consistency, idempotency, and payment systems.",
        "senior_comp": "$185k-225k | 15% | $400k/4yr RSU",
        "staff_comp": "$230k-275k | 20% | $750k/4yr RSU"
    },
    "airbnb": {
        "rounds": "Recruiter + 2x Coding + System Design + cross-functional",
        "focus": ["SQL (heavy)", "Python", "Spark", "Experiment design / A/B testing"],
        "style": "SQL and metrics are heavily emphasized even for data engineers.",
        "glassdoor_tip": "Expect a complex multi-table SQL query to compute business metrics from scratch.",
        "senior_comp": "$175k-215k | 15% | $350k/4yr RSU",
        "staff_comp": "$220k-260k | 20% | $600k/4yr RSU"
    },
    "databricks": {
        "rounds": "Phone Screen + Take-home + 3x Virtual Technical Rounds",
        "focus": ["Spark internals", "Delta Lake", "Python", "Distributed query optimization"],
        "style": "Deep technical. Be prepared to discuss Spark and Delta Lake architecture.",
        "glassdoor_tip": "They will probe deeply on Spark optimization — DAG, shuffles, partitioning.",
        "senior_comp": "$190k-230k | 15% | $450k/4yr RSU",
        "staff_comp": "$240k-280k | 20% | $900k/4yr RSU"
    },
    "cloudflare": {
        "rounds": "Recruiter + Technical Phone + 2x Technical Onsite + Hiring Manager",
        "focus": ["Systems programming", "Data pipelines at global scale", "Golang/Python", "ClickHouse"],
        "style": "Network and systems focus. Unique stack — be familiar with ClickHouse.",
        "glassdoor_tip": "Questions often involve designing analytics systems for millions of requests per second.",
        "senior_comp": "$180k-220k | 15% | $350k/4yr RSU",
        "staff_comp": "$230k-270k | 20% | $700k/4yr RSU"
    },
    "coinbase": {
        "rounds": "Recruiter + 2x Coding + System Design + Manager Round",
        "focus": ["SQL", "Python", "Blockchain data concepts", "Real-time streaming"],
        "style": "Mix of LeetCode and domain-specific. Crypto/fintech context helps.",
        "glassdoor_tip": "Understand how blockchain transaction data differs from traditional OLTP.",
        "senior_comp": "$170k-210k | 15% | $300k/4yr RSU",
        "staff_comp": "$220k-260k | 20% | $550k/4yr RSU"
    },
    "default": {
        "rounds": "Recruiter Screen → Technical Phone → Onsite (Coding + System Design) → Final",
        "focus": ["Python", "SQL", "Distributed Systems", "Data Modeling"],
        "style": "Standard Big Tech loop. Focus on communication and problem-solving approach.",
        "glassdoor_tip": "Always clarify requirements before coding. Walk through examples first.",
        "senior_comp": "$170k-210k | 15% | $300k/4yr RSU",
        "staff_comp": "$220k-260k | 20% | $550k/4yr RSU"
    },
    "snowflake": {
        "rounds": "Recruiter + Technical Phone + 3x onsite (SQL, SD, Behavioral)",
        "focus": ["Advanced SQL", "Snowflake architecture", "Data modeling", "dbt"],
        "style": "Heavy SQL — go beyond syntax into query optimization and EXPLAIN plans.",
        "glassdoor_tip": "Know Snowflake micro-partitioning, clustering keys, and virtual warehouse tiers deeply.",
        "senior_comp": "$200k-240k | 15-20% | $450k/4yr RSU",
        "staff_comp": "$250k-300k | 20-25% | $850k/4yr RSU"
    },
    "confluent": {
        "rounds": "Recruiter + Technical Phone + 3x Technical Onsite",
        "focus": ["Kafka internals", "Stream processing", "Event-driven architecture", "Java/Python"],
        "style": "Kafka is their product — depth matters more than breadth here.",
        "glassdoor_tip": "Expect deep Kafka questions: exactly-once semantics, ISR, consumer group rebalancing.",
        "senior_comp": "$190k-230k | 15% | $400k/4yr RSU",
        "staff_comp": "$240k-290k | 20% | $750k+/4yr RSU"
    },
    "palantir": {
        "rounds": "Recruiter + Decomp Session + 2x Coding + Hiring Manager",
        "focus": ["Problem decomposition", "Data modeling", "Python", "LeetCode medium"],
        "style": "Unique 'Decomp' round: break a vague business problem into an engineering solution.",
        "glassdoor_tip": "The Decomp is the differentiator — practice framing messy problems into data models.",
        "senior_comp": "$180k-220k | 20% | $400k/4yr Equity",
        "staff_comp": "$230k-280k | 25% | $800k+/4yr Equity"
    },
    "janestreet": {
        "rounds": "The famous 'Probability & Logic' screen + 3x Coding (O'Caml/Python) + System Architecture",
        "focus": ["Low-latency systems", "Probability", "Algorithms", "Concurrency"],
        "style": "Exceedingly high bar. Focus on mathematical correctness and systems fundamentals.",
        "glassdoor_tip": "They don't care if you know a specific framework; they care if you can think in first principles.",
        "senior_comp": "$300k-400k | $200k+ Cash Bonus | No RSU (Cash-heavy)",
        "staff_comp": "$450k-600k+ | $400k+ Cash Bonus | High Performance Incentives"
    }
}

DSA_QUESTIONS = [
    {
        "id": "DSA-001",
        "difficulty": "Medium",
        "topic": "Arrays",
        "title": "Sliding Window — Max Sum Subarray of Size K",
        "prompt": "Given an array of integers and a number k, find the maximum sum of a subarray of size k.",
        "hint": "Use a sliding window: add the next element, subtract the last element, track the max.",
        "companies": ["Google", "Stripe", "OpenAI"],
        "followup": "What if the subarray size is variable and the sum must be > threshold?"
    },
    {
        "id": "DSA-002",
        "difficulty": "Medium",
        "topic": "Hash Maps",
        "title": "Two Sum / Group Anagrams",
        "prompt": "Given a list of strings, group all anagrams together.",
        "hint": "Sort each string as a key in a hashmap — anagrams will share the same sorted key.",
        "companies": ["Airbnb", "Databricks"],
        "followup": "Optimize for a streaming input where strings arrive one at a time."
    },
    {
        "id": "DSA-003",
        "difficulty": "Hard",
        "topic": "Graphs",
        "title": "Task Scheduler / Topological Sort",
        "prompt": "Given a list of tasks and their prerequisites, find a valid execution order (or detect a cycle).",
        "hint": "Use Kahn's algorithm (BFS-based topological sort). Track in-degrees.",
        "companies": ["Anthropic", "Palantir", "Stripe"],
        "followup": "What if some tasks can run in parallel? How do you minimize total wall-clock time?"
    },
    {
        "id": "DSA-004",
        "difficulty": "Easy",
        "topic": "Recursion / DP",
        "title": "Fibonacci with Memoization",
        "prompt": "Implement Fibonacci using recursion, then optimize with memoization, then with DP.",
        "hint": "Cache results in a dict (top-down). Then build bottom-up to eliminate the call stack.",
        "companies": ["Meta", "Amazon"],
        "followup": "Extend to count paths in a grid (2D DP)."
    },
    {
        "id": "DSA-005",
        "difficulty": "Hard",
        "topic": "Heaps",
        "title": "Top K Frequent Elements",
        "prompt": "Given an array, return the k most frequent elements.",
        "hint": "Use a min-heap of size k. Or bucket sort by frequency for O(n) solution.",
        "companies": ["Databricks", "Confluent", "Stripe"],
        "followup": "What if the array is a data stream? How do you maintain top K in real time?"
    },
    {
        "id": "DSA-006",
        "difficulty": "Medium",
        "topic": "Binary Search",
        "title": "Search in Rotated Sorted Array",
        "prompt": "Given a rotated sorted array, find a target value in O(log n).",
        "hint": "Modified binary search: first determine which half is sorted, then check if target is in that half.",
        "companies": ["Google", "Palantir", "Coinbase"],
        "followup": "What if duplicates exist in the array?"
    },
    {
        "id": "DSA-007",
        "difficulty": "Hard",
        "topic": "Dynamic Programming",
        "title": "Longest Increasing Subsequence",
        "prompt": "Given an unsorted array of integers, find the length of the longest strictly increasing subsequence.",
        "hint": "O(n²) with DP; O(n log n) with binary search + patience sorting.",
        "companies": ["Anthropic", "OpenAI", "Stripe"],
        "followup": "Can you reconstruct the actual subsequence, not just its length?"
    },
    {
        "id": "DSA-008",
        "difficulty": "Medium",
        "topic": "Two Pointers",
        "title": "Container With Most Water",
        "prompt": "Given an array of heights, find two lines that together with the x-axis forms a container that holds the most water.",
        "hint": "Use two pointers at each end. Move the pointer with the smaller height inward each time.",
        "companies": ["Airbnb", "DoorDash"],
        "followup": "What if heights can change dynamically? How would you maintain the answer?"
    }
]

SQL_QUESTIONS = [
    {
        "id": "SQL-001",
        "difficulty": "Medium",
        "topic": "Window Functions",
        "title": "Rolling 7-Day Revenue",
        "prompt": "Given a `transactions(user_id, amount, date)` table, compute the rolling 7-day revenue per user.",
        "hint": "Use `SUM(amount) OVER (PARTITION BY user_id ORDER BY date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)`.",
        "companies": ["Airbnb", "Stripe", "Coinbase"]
    },
    {
        "id": "SQL-002",
        "difficulty": "Hard",
        "topic": "Self Joins",
        "title": "Find Users Who Appear on Consecutive Days",
        "prompt": "Given `events(user_id, event_date)`, find all users who have activity on at least 3 consecutive days.",
        "hint": "Use `LEAD` and `LAG` window functions, or a self-join with `DATEDIFF = 1`.",
        "companies": ["Meta", "LinkedIn", "Databricks"]
    },
    {
        "id": "SQL-003",
        "difficulty": "Medium",
        "topic": "Aggregation",
        "title": "Retention Cohort Analysis",
        "prompt": "Given `signups(user_id, signup_date)` and `logins(user_id, login_date)`, calculate Month-1 retention by signup cohort.",
        "hint": "Truncate signup and login dates to month, join, and calculate distinct users who logged in month+1.",
        "companies": ["Airbnb", "DoorDash", "Robinhood"]
    },
    {
        "id": "SQL-004",
        "difficulty": "Hard",
        "topic": "Subqueries",
        "title": "Median Salary per Department",
        "prompt": "Without using PERCENTILE_CONT, find the median salary for each department.",
        "hint": "Use ROW_NUMBER() and COUNT() to find rows at the middle position after partitioning by department.",
        "companies": ["Stripe", "Palantir", "OpenAI"]
    },
    {
        "id": "SQL-005",
        "difficulty": "Hard",
        "topic": "Gaps and Islands",
        "title": "Find Sessions from Activity Logs",
        "prompt": "Given user_activity(user_id, timestamp), identify contiguous 'sessions' where the gap between events is < 30 minutes.",
        "hint": "Use LAG to compute prev_timestamp, mark session_starts where gap > 30 min, then cumulative SUM to assign session IDs.",
        "companies": ["Airbnb", "Databricks", "Snowflake"]
    },
    {
        "id": "SQL-006",
        "difficulty": "Medium",
        "topic": "CTEs & Ranking",
        "title": "Second Highest Salary per Department",
        "prompt": "Find the employee with the second highest salary in each department (handle ties).",
        "hint": "Use DENSE_RANK() OVER (PARTITION BY dept ORDER BY salary DESC), then filter where rank = 2.",
        "companies": ["Meta", "Google", "Coinbase"]
    },
    {
        "id": "SQL-007",
        "difficulty": "Hard",
        "topic": "Funnel Analysis",
        "title": "Conversion Funnel from Event Logs",
        "prompt": "Given events(user_id, event_name, timestamp) with events [signup, onboarding, first_purchase], compute the conversion rate at each funnel step for each acquisition_channel.",
        "hint": "Pivot using conditional COUNT(DISTINCT user_id) with CASE WHEN, grouped by channel.",
        "companies": ["DoorDash", "Robinhood", "Coinbase"]
    }
]

SYSTEM_DESIGN_QUESTIONS = [
    {
        "id": "SD-001",
        "difficulty": "Senior",
        "topic": "Data Pipelines",
        "title": "Design a Real-Time Feature Store",
        "prompt": "Design a system that serves ML features in real-time (< 10ms latency) for a model serving 100k RPS. Also supports batch feature backfilling.",
        "key_points": ["Offline store (Delta Lake/S3)", "Online store (Redis/DynamoDB)", "Consistency between offline/online", "Monitoring for data drift"],
        "companies": ["Anthropic", "OpenAI", "Databricks"]
    },
    {
        "id": "SD-002",
        "difficulty": "Senior",
        "topic": "Streaming",
        "title": "Design a Real-Time Fraud Detection Pipeline",
        "prompt": "Design a streaming data pipeline to detect fraudulent transactions in real-time (< 1 second) at Stripe's scale (millions of transactions/day).",
        "key_points": ["Kafka for ingestion", "Flink/Spark Streaming for processing", "Feature engineering on stream", "Low-latency model inference"],
        "companies": ["Stripe", "Coinbase", "Robinhood"]
    },
    {
        "id": "SD-003",
        "difficulty": "Staff",
        "topic": "Data Lakehouse",
        "title": "Design a Petabyte-Scale Analytics Platform",
        "prompt": "You are asked to build a new analytics platform for a company with 500TB of data today, growing to 10PB. Design the storage, compute, and query layer.",
        "key_points": ["Delta Lake/Iceberg for storage", "Spark for ETL", "Trino/Presto for ad-hoc", "Cost optimization (partition pruning, Z-ordering)", "Governance (Unity Catalog)"],
        "companies": ["Databricks", "Snowflake", "Airbnb"]
    },
    {
        "id": "SD-004",
        "difficulty": "Mid",
        "topic": "Data Quality",
        "title": "Design a Data Observability System",
        "prompt": "Design a system that automatically detects data quality issues (missing data, schema drift, outliers) across 500 production pipelines and alerts owners.",
        "key_points": ["Metadata collection", "Anomaly detection (volume, freshness, distribution)", "Alerting with Tier routing", "Lineage tracking"],
        "companies": ["Palantir", "Confluent", "Cloudflare"]
    },
    {
        "id": "SD-005",
        "difficulty": "Senior",
        "topic": "Streaming",
        "title": "Design a CDC (Change Data Capture) Pipeline",
        "prompt": "Design a system to replicate changes from a PostgreSQL OLTP database (1M writes/day) to a data warehouse in near-real-time (<5 min lag), handling schema evolution gracefully.",
        "key_points": ["Debezium for CDC via Postgres WAL", "Kafka as the message bus", "Schema registry for evolution", "Idempotent writes to the warehouse", "Exactly-once semantics"],
        "companies": ["Stripe", "Airbnb", "Confluent"]
    },
    {
        "id": "SD-006",
        "difficulty": "Staff",
        "topic": "Cost Optimization",
        "title": "Reduce Cloud Data Warehouse Costs by 60%",
        "prompt": "Your Snowflake bill is $2M/month and growing. Walk through your investigation and optimization approach.",
        "key_points": ["Query profiling and identifying expensive queries", "Data clustering and pruning", "Materialized views for repeated aggregations", "Warehouse auto-suspension policies", "Result caching strategies"],
        "companies": ["Snowflake", "Airbnb", "DoorDash"]
    }
]

# ---------- NEW: SPARK QUESTIONS ----------
SPARK_QUESTIONS = [
    {
        "id": "SPARK-001",
        "difficulty": "Medium",
        "topic": "Fundamentals",
        "title": "Narrow vs Wide Transformations",
        "prompt": "Explain the difference between narrow and wide transformations in Spark. Give 3 examples of each and explain when a shuffle is triggered.",
        "hint": "Narrow: map, filter, union (no shuffle). Wide: groupByKey, join, distinct (shuffle across partitions).",
        "companies": ["Databricks", "Airbnb", "Anthropic"],
        "followup": "How does Spark's query optimizer (Catalyst) reduce unnecessary shuffles?"
    },
    {
        "id": "SPARK-002",
        "difficulty": "Hard",
        "topic": "Performance",
        "title": "Debug a Slow Spark Job",
        "prompt": "A Spark job processing 1TB of data takes 3 hours but should run in 20 minutes. Walk through your debugging methodology step by step.",
        "hint": "Check: (1) Data skew via Spark UI Stage page, (2) Shuffle size, (3) Spill to disk indicators, (4) GC overhead, (5) Partition count vs cluster cores.",
        "companies": ["Databricks", "OpenAI", "Confluent"],
        "followup": "What is salting and when would you use it to fix data skew?"
    },
    {
        "id": "SPARK-003",
        "difficulty": "Hard",
        "topic": "Joins",
        "title": "Broadcast Join vs Sort-Merge Join",
        "prompt": "You have two DataFrames: one with 10TB of events, one with 500MB of user dimensions. How do you join them efficiently?",
        "hint": "Use broadcast join for the small dimension table. Set spark.sql.autoBroadcastJoinThreshold or use broadcast() hint explicitly.",
        "companies": ["Databricks", "Airbnb", "Stripe"],
        "followup": "What is a bucket join and when is it more efficient than both alternatives?"
    },
    {
        "id": "SPARK-004",
        "difficulty": "Hard",
        "topic": "Memory Management",
        "title": "Spark Memory Tuning",
        "prompt": "Your Spark executors are throwing OutOfMemoryError during a groupBy + aggregation on a 500M row dataset. What do you do?",
        "hint": "Options: (1) Increase spark.executor.memory, (2) Tune spark.memory.fraction, (3) Use repartition to reduce partition size, (4) Switch from groupByKey to reduceByKey (less shuffle data).",
        "companies": ["Databricks", "Palantir", "Cloudflare"],
        "followup": "What is the difference between spark.executor.memory and spark.memory.offHeap?"
    },
    {
        "id": "SPARK-005",
        "difficulty": "Senior",
        "topic": "Delta Lake",
        "title": "Delta Lake ACID Transactions",
        "prompt": "How does Delta Lake implement ACID transactions without traditional row-level locking? Explain the transaction log mechanism.",
        "hint": "Delta uses the _delta_log directory: each transaction appends a JSON file (e.g., 00000.json). Reads snapshot the log at query time. Conflicts detected via optimistic concurrency control.",
        "companies": ["Databricks", "Anthropic", "Snowflake"],
        "followup": "How does OPTIMIZE with Z-ORDER work internally and when should you use it?"
    },
    {
        "id": "SPARK-006",
        "difficulty": "Medium",
        "topic": "Streaming",
        "title": "Spark Structured Streaming — Watermarking",
        "prompt": "In a Spark Structured Streaming job, late-arriving events are corrupting your aggregation windows. How do you fix it?",
        "hint": "Use withWatermark() to define maximum event lateness. Spark will wait that duration before finalizing window results and clean up state.",
        "companies": ["Airbnb", "Confluent", "Stripe"],
        "followup": "What is the trade-off between watermark latency and memory usage?"
    },
    {
        "id": "SPARK-007",
        "difficulty": "Staff",
        "topic": "Adaptive Query Execution",
        "title": "Adaptive Query Execution (AQE) Deep Dive",
        "prompt": "Explain Spark's Adaptive Query Execution. What three major problems does it solve and what are its limitations?",
        "hint": "AQE post-shuffle optimization: (1) Dynamic coalescing of small partitions, (2) Switch to broadcast join if one side turns out small, (3) Dynamic skew join splitting.",
        "companies": ["Databricks", "OpenAI", "Anthropic"],
        "followup": "When would you disable AQE? Are there scenarios where it makes performance worse?"
    }
]
