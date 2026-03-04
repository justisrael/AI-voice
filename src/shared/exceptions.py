"""Custom exceptions for the application."""


class AppException(Exception):
    """Base exception for all application errors."""
    
    def __init__(self, message: str, code: str = "APP_ERROR"):
        self.message = message
        self.code = code
        super().__init__(self.message)


class ConfigurationError(AppException):
    """Configuration or environment error."""
    
    def __init__(self, message: str):
        super().__init__(message, "CONFIG_ERROR")


class AudioProcessingError(AppException):
    """Audio processing error."""
    
    def __init__(self, message: str):
        super().__init__(message, "AUDIO_PROCESSING_ERROR")


class TranscriptionError(AppException):
    """Transcription service error."""
    
    def __init__(self, message: str):
        super().__init__(message, "TRANSCRIPTION_ERROR")


class StorageError(AppException):
    """Storage service error."""
    
    def __init__(self, message: str):
        super().__init__(message, "STORAGE_ERROR")


class ValidationError(AppException):
    """Validation error."""
    
    def __init__(self, message: str):
        super().__init__(message, "VALIDATION_ERROR")
