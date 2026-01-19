class CodeIntelligenceError(Exception):
    """Base exception for the platform"""


class ConfigurationError(CodeIntelligenceError):
    pass


class IngestionError(CodeIntelligenceError):
    pass


class ParsingError(CodeIntelligenceError):
    pass
