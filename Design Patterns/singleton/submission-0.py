class Singleton:
    single_instance = None
    val = None
    # In python consider this method as the 'getInstance'
    def getInstance(cls):
        if not Singleton.single_instance:
            Singleton.single_instance = Singleton()
        return Singleton.single_instance
    def getValue(self) -> str:
        return Singleton.val
    def setValue(self, value: str):
        Singleton.val = value
