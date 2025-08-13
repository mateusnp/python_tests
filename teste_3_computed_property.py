class computed_property:
    """
    Decorator que implementa uma propriedade computada com cache baseado em dependências.
    """
    
    def __init__(self, *dependencies):
        self.dependencies = dependencies
        self.getter = None
        self.setter_func = None
        self.deleter_func = None
        self.name = None
        
    def __set_name__(self, owner, name):
        self.name = name
        
    def __get__(self, instance, owner):
        if instance is None:
            return self
            
        cache_attr = f'_computed_cache_{self.name}'
        deps_attr = f'_computed_deps_{self.name}'
        
        if hasattr(instance, cache_attr) and hasattr(instance, deps_attr):
            current_deps = {}
            for dep in self.dependencies:
                if hasattr(instance, dep):
                    current_deps[dep] = getattr(instance, dep)
                
            old_deps = getattr(instance, deps_attr)
            
            if current_deps == old_deps:
                return getattr(instance, cache_attr)
        
        if self.getter is None:
            raise AttributeError(f"'{owner.__name__}' object has no getter for '{self.name}'")
            
        value = self.getter(instance)
        
        setattr(instance, cache_attr, value)
        
        current_deps = {}
        for dep in self.dependencies:
            if hasattr(instance, dep):
                current_deps[dep] = getattr(instance, dep)
        setattr(instance, deps_attr, current_deps)
        
        return value
        
    def __set__(self, instance, value):
        if self.setter_func is None:
            raise AttributeError(f"can't set attribute '{self.name}'")
        
        self._invalidate_cache(instance)
        self.setter_func(instance, value)
        
    def __delete__(self, instance):
        if self.deleter_func is None:
            raise AttributeError(f"can't delete attribute '{self.name}'")
            
        self._invalidate_cache(instance)
        self.deleter_func(instance)
        
    def _invalidate_cache(self, instance):
        cache_attr = f'_computed_cache_{self.name}'
        deps_attr = f'_computed_deps_{self.name}'
        
        if hasattr(instance, cache_attr):
            delattr(instance, cache_attr)
        if hasattr(instance, deps_attr):
            delattr(instance, deps_attr)
        
    def __call__(self, func):
        self.getter = func
        return self
        
    def setter(self, func):
        self.setter_func = func
        return self
        
    def deleter(self, func):
        self.deleter_func = func
        return self

# Testes
if __name__ == "__main__":
    from math import sqrt
    
    print("=== TESTE COMPUTED_PROPERTY ===")
    
    # Teste 1: Vector
    class Vector:
        def __init__(self, x, y, z, color=None):
            self.x, self.y, self.z = x, y, z
            self.color = color
            
        @computed_property('x', 'y', 'z')
        def magnitude(self):
            print('computing magnitude')
            return sqrt(self.x**2 + self.y**2 + self.z**2)

    v = Vector(9, 2, 6)
    print("Primeira chamada:")
    print(v.magnitude)
    print("Mudando cor (não deve recomputar):")
    v.color = 'red'
    print(v.magnitude)
    print("Mudando y (deve recomputar):")
    v.y = 18
    print(v.magnitude)
    
    # Teste 2: Circle com setter/deleter
    class Circle:
        def __init__(self, radius=1):
            self.radius = radius
            
        @computed_property('radius')
        def diameter(self):
            return self.radius * 2
            
        @diameter.setter
        def diameter(self, diameter):
            self.radius = diameter / 2
            
        @diameter.deleter
        def diameter(self):
            self.radius = 0

    circle = Circle()
    print(f"\nDiameter inicial: {circle.diameter}")
    circle.diameter = 3
    print(f"Radius após setter: {circle.radius}")
    del circle.diameter
    print(f"Radius após deleter: {circle.radius}")
    
    print("✅ Teste concluído com sucesso!")
