from typing import Optional
# Se usa el patron de diseño de singleton para la configuracion global de la aplicacion

class Config:
    _instance: Optional["Config"] = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)
            # valores default
            cls._instance.debug = False
            cls._instance.env = "production"
            cls._instance.language = "es"
        return cls._instance

    def set(self, *, debug: bool = None, env: str = None, language: str = None):
        if debug is not None:
            self.debug = debug
        if env is not None:
            self.env = env
        if language is not None:
            self.language = language

    def __repr__(self):
        return f"<Config debug={self.debug} env='{self.env}' language='{self.language}'>"
