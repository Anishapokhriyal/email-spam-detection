from .data_loader import DataLoader
from .preprocessor import EmailPreprocessor
from .feature_extractor import FeatureExtractor
from .model_trainer import SpamDetectionModel
from .evaluator import ModelEvaluator
from .predictor import SpamPredictor

# Optional imports for monitoring (may fail if dependencies not available)
try:
    from .email_monitor import EmailMonitor
    from .sms_notifier import SMSNotifier
    from .spam_monitor import SpamMonitorService
except ImportError:
    # Monitoring components not available
    pass
