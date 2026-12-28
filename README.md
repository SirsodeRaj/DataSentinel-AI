## Data Ingestion Engine

The Data Ingestion Engine provides a reusable interface for loading and validating structured datasets before data profiling and quality analysis.

### Implemented Features

- CSV and Excel (.xlsx) file ingestion
- Automatic file format identification
- File existence and path validation
- Unsupported format detection
- Empty dataset detection
- Dataset metadata extraction
- Memory usage and file size calculation
- Custom exception handling
- Application logging
- Automated unit tests

### Run the Ingestion Engine

```bash
python generate_data.py
python main.py
```

### Run Unit Tests

```bash
python -m pytest tests/test_ingestion.py -v
```

### Development Progress

- [x] Project initialization
- [x] Synthetic dataset generation
- [x] Data ingestion engine
- [ ] Automated data profiling
- [ ] Data quality validation
- [ ] Data health scoring
- [ ] Machine learning anomaly detection
- [ ] Statistical data drift monitoring
- [ ] Interactive dashboard
- [ ] Backend and database integration
- [ ] Generative AI recommendations
- [ ] n8n automation
- [ ] Deployment