"""Target job roles, required skills and learning-roadmap content."""

from .skills_db import display

ROLES = {
    "AI Engineer": {
        "required": ["python", "machine_learning", "deep_learning", "nlp", "sql", "git",
                     "data_prep", "tensorflow", "mlops", "docker", "model_deployment"],
        "nice": ["pytorch", "llm", "genai", "fastapi", "flask", "aws", "transformers", "rag", "langchain"],
        "description": "Builds, trains and deploys artificial intelligence applications using machine learning, "
                       "deep learning and natural language processing, and ships models to production APIs.",
    },
    "Machine Learning Engineer": {
        "required": ["python", "machine_learning", "scikit_learn", "deep_learning", "sql", "git", "data_prep",
                     "feature_engineering", "mlops", "docker", "model_deployment", "pandas", "numpy"],
        "nice": ["tensorflow", "pytorch", "kubernetes", "aws", "ci_cd", "airflow"],
        "description": "Designs machine learning pipelines, trains and evaluates models, performs feature "
                       "engineering and productionises models with MLOps practices.",
    },
    "Data Scientist": {
        "required": ["python", "statistics", "machine_learning", "sql", "pandas", "numpy", "data_prep", "data_viz"],
        "nice": ["scikit_learn", "feature_engineering", "ab_testing", "time_series", "tableau", "power_bi",
                 "deep_learning", "git"],
        "description": "Analyses data, applies statistics and predictive modeling, builds visualizations and "
                       "communicates insights to drive business decisions.",
    },
    "NLP Engineer": {
        "required": ["python", "nlp", "machine_learning", "deep_learning", "transformers", "huggingface",
                     "pytorch", "sql", "git"],
        "nice": ["llm", "rag", "langchain", "docker", "fastapi", "tensorflow", "vector_db"],
        "description": "Develops natural language processing systems such as text classification, named entity "
                       "recognition, semantic search and language model applications using transformers.",
    },
    "Generative AI Engineer": {
        "required": ["python", "llm", "genai", "prompt_engineering", "langchain", "rag", "vector_db",
                     "transformers", "fastapi", "git", "docker"],
        "nice": ["pytorch", "huggingface", "aws", "mlops"],
        "description": "Builds generative AI products with large language models, prompt engineering, "
                       "retrieval augmented generation and vector databases.",
    },
    "Computer Vision Engineer": {
        "required": ["python", "computer_vision", "opencv", "deep_learning", "pytorch", "tensorflow",
                     "numpy", "git", "docker"],
        "nice": ["model_deployment", "cpp", "mlops", "aws"],
        "description": "Creates image and video understanding systems including object detection, "
                       "classification and segmentation using deep learning and OpenCV.",
    },
    "Data Analyst": {
        "required": ["sql", "excel", "python", "pandas", "data_viz", "statistics", "power_bi", "tableau"],
        "nice": ["etl", "ab_testing", "git"],
        "description": "Queries databases, cleans data and builds dashboards and reports that explain "
                       "business performance using SQL, Excel and visualization tools.",
    },
    "Data Engineer": {
        "required": ["python", "sql", "etl", "airflow", "spark", "aws", "docker", "git", "postgresql"],
        "nice": ["kafka", "hadoop", "kubernetes", "terraform", "ci_cd"],
        "description": "Designs and maintains scalable data pipelines, warehouses and ETL workflows "
                       "using Spark, Airflow, SQL and cloud platforms.",
    },
    "Backend Developer": {
        "required": ["python", "rest_api", "sql", "git", "docker", "postgresql", "linux"],
        "nice": ["flask", "fastapi", "django", "redis", "aws", "ci_cd", "microservices"],
        "description": "Builds server side applications, REST APIs and database backed services "
                       "with Python frameworks, containers and cloud deployment.",
    },
    "Full Stack Developer": {
        "required": ["javascript", "html", "css", "react", "nodejs", "rest_api", "sql", "git", "python"],
        "nice": ["typescript", "mongodb", "docker", "aws", "ci_cd"],
        "description": "Develops complete web applications covering responsive frontends, backend APIs "
                       "and databases using JavaScript, React and Node.js.",
    },
    "DevOps Engineer": {
        "required": ["linux", "docker", "kubernetes", "ci_cd", "git", "aws", "terraform", "bash",
                     "github_actions", "python"],
        "nice": ["azure", "gcp", "mlops"],
        "description": "Automates build, test and deployment pipelines and manages cloud infrastructure "
                       "with containers, Kubernetes and infrastructure as code.",
    },
}

DEFAULT_ROLE = "AI Engineer"


def role_document(role: str) -> str:
    """Text used as the 'job description' for TF-IDF / semantic matching."""
    data = ROLES[role]
    names = [display(k) for k in data["required"]] * 2 + [display(k) for k in data["nice"]]
    return f"{role}. {data['description']} Skills: " + ", ".join(names) + "."


# skill key -> (roadmap step title, [two learning bullets])
LEARN = {
    "mlops": ("MLOps Basics", ["ML pipeline", "Experiment tracking"]),
    "docker": ("Docker & Deploy", ["Docker fundamentals", "Containerize your app"]),
    "model_deployment": ("Model Deployment", ["Deploy with Flask/FastAPI", "Use Render / AWS"]),
    "kubernetes": ("Kubernetes Basics", ["Pods, services, deployments", "Run a local cluster"]),
    "aws": ("AWS Fundamentals", ["EC2, S3 and IAM basics", "Deploy an app on AWS"]),
    "azure": ("Azure Fundamentals", ["App Service and storage", "Deploy a container"]),
    "gcp": ("Google Cloud Basics", ["Cloud Run and storage", "Vertex AI intro"]),
    "sql": ("SQL Essentials", ["Joins and aggregations", "Window functions practice"]),
    "git": ("Git & GitHub", ["Branching and pull requests", "Publish projects on GitHub"]),
    "nlp": ("NLP Foundations", ["Tokenization, TF-IDF, embeddings", "Build a text classifier"]),
    "deep_learning": ("Deep Learning", ["Neural network basics", "Train a CNN / RNN"]),
    "tensorflow": ("TensorFlow & Keras", ["Build models with Keras", "Save and serve a model"]),
    "pytorch": ("PyTorch Basics", ["Tensors and autograd", "Train a custom model"]),
    "data_prep": ("Data Preprocessing", ["Cleaning and missing values", "Scaling and encoding"]),
    "feature_engineering": ("Feature Engineering", ["Feature selection", "Encoding and scaling"]),
    "statistics": ("Statistics", ["Distributions and testing", "Regression analysis"]),
    "scikit_learn": ("Scikit-learn", ["Pipelines and model selection", "Cross-validation"]),
    "transformers": ("Transformers", ["Attention and BERT basics", "Fine-tune a model"]),
    "huggingface": ("Hugging Face", ["Pipelines and tokenizers", "Fine-tune and share a model"]),
    "llm": ("LLM Applications", ["Prompting and APIs", "Build a Gemini powered app"]),
    "genai": ("Generative AI", ["Generative AI concepts", "Build a Gemini powered app"]),
    "rag": ("RAG Systems", ["Chunking and embeddings", "Build a document Q&A bot"]),
    "langchain": ("LangChain", ["Chains and agents", "Tool calling"]),
    "vector_db": ("Vector Databases", ["Embeddings and indexing", "FAISS / Chroma project"]),
    "prompt_engineering": ("Prompt Engineering", ["Prompt patterns", "Evaluate prompt quality"]),
    "computer_vision": ("Computer Vision", ["Image classification", "Object detection project"]),
    "opencv": ("OpenCV", ["Image processing basics", "Real-time video demo"]),
    "fastapi": ("FastAPI", ["Build REST endpoints", "Validation with Pydantic"]),
    "flask": ("Flask", ["Routes and templates", "Build a small web app"]),
    "rest_api": ("REST APIs", ["Design clean endpoints", "Authentication basics"]),
    "ci_cd": ("CI/CD", ["GitHub Actions workflow", "Automated tests and deploy"]),
    "github_actions": ("GitHub Actions", ["Write a workflow", "Automate tests"]),
    "linux": ("Linux & Shell", ["Command line fluency", "Process and permissions"]),
    "terraform": ("Infrastructure as Code", ["Terraform basics", "Provision a cloud VM"]),
    "airflow": ("Apache Airflow", ["DAGs and operators", "Schedule a pipeline"]),
    "spark": ("Apache Spark", ["PySpark DataFrames", "Process a large dataset"]),
    "etl": ("ETL Pipelines", ["Extract, transform, load", "Build a small pipeline"]),
    "pandas": ("Pandas", ["DataFrames and grouping", "Clean a messy dataset"]),
    "numpy": ("NumPy", ["Arrays and broadcasting", "Vectorised computation"]),
    "data_viz": ("Data Visualization", ["Matplotlib and Seaborn", "Build a dashboard"]),
    "power_bi": ("Power BI", ["Data modelling", "Publish a dashboard"]),
    "tableau": ("Tableau", ["Charts and dashboards", "Publish a workbook"]),
    "excel": ("Advanced Excel", ["Pivot tables", "Lookup formulas"]),
    "react": ("React", ["Components and hooks", "Build a single page app"]),
    "javascript": ("JavaScript", ["ES6 fundamentals", "Async and fetch"]),
    "nodejs": ("Node.js", ["Express server", "Connect to a database"]),
    "html": ("HTML", ["Semantic markup", "Accessible forms"]),
    "css": ("CSS", ["Flexbox and grid", "Responsive design"]),
    "postgresql": ("PostgreSQL", ["Schema design", "Indexes and queries"]),
}

FINAL_STEP = ("Build & Showcase", ["End-to-end project", "Update resume & GitHub"])


def learn_for(key: str):
    if key in LEARN:
        return LEARN[key]
    name = display(key)
    return (f"{name} Essentials", [f"Learn core {name} concepts", f"Build a mini project with {name}"])
