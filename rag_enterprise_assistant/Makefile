.PHONY: install run-api run-ui generate-data ingest test clean

install:
	pip install -r requirements.txt

generate-data:
	python scripts/generate_sample_data.py

ingest:
	python scripts/ingest_data.py

run-api:
	uvicorn app.api.main:app --host 0.0.0.0 --port 8000 --reload

run-ui:
	streamlit run streamlit_app/app.py

test:
	pytest tests/ -v

clean:
	rm -rf data/chroma_db
	rm -rf data/analytics.db
	find . -type d -name "__pycache__" -exec rm -rf {} +
