import json
import os
import glob
from datetime import datetime
from utils.config import HISTORY_DIR, REPORTS_DIR
from utils.logger import get_logger

logger = get_logger(__name__)

def save_experiment(experiment_data: dict) -> str:
    """Saves experiment results to a JSON file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"experiment_{timestamp}.json"
    filepath = os.path.join(HISTORY_DIR, filename)
    
    experiment_data['timestamp'] = timestamp
    
    try:
        with open(filepath, 'w') as f:
            json.dump(experiment_data, f, indent=4)
        logger.info(f"Experiment saved to {filepath}")
        return filepath
    except Exception as e:
        logger.error(f"Failed to save experiment: {str(e)}")
        return ""

def load_all_experiments() -> list:
    """Loads all saved experiments from the history directory."""
    experiments = []
    file_pattern = os.path.join(HISTORY_DIR, "*.json")
    for filepath in glob.glob(file_pattern):
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
                experiments.append(data)
        except Exception as e:
            logger.error(f"Failed to load experiment {filepath}: {str(e)}")
            
    # Sort by timestamp descending
    experiments.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
    return experiments

def export_to_csv(dataframe, filename: str) -> str:
    """Exports a pandas DataFrame to CSV."""
    filepath = os.path.join(REPORTS_DIR, filename)
    try:
        dataframe.to_csv(filepath, index=False)
        logger.info(f"Report exported to {filepath}")
        return filepath
    except Exception as e:
        logger.error(f"Failed to export report: {str(e)}")
        return ""
