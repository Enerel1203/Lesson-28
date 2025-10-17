class vehicle:

    def __init__(self, name, max_speed, miledge):
        self.name= name
        self.max_speed= max_speed
        self.miledge= miledge

class bus(vehicle):
    pass

school_bus= bus('School Volvo', 180, 12)
print('Vehicle name:', school_bus.name, 'Speed:', school_bus.max_speed, 'Miledge:', school_bus.miledge)
