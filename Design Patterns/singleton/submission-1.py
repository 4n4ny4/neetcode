class Singleton:
    single_instance = None
    # In python consider this method as the 'getInstance'
    def getInstance(cls):
        if not Singleton.single_instance:
            Singleton.single_instance = Singleton()
        return Singleton.single_instance
    def getValue(self) -> str:
        return Singleton.single_instance.val
    def setValue(self, value: str):
        if not Singleton.single_instance:
            self.getInstance()
        Singleton.single_instance.val = value
