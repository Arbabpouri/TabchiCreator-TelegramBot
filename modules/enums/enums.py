from enum import IntEnum, StrEnum, unique

@unique
class TabchiExtensionTime(IntEnum):
    plan_one = 30
    plan_two = 60
    plan_three = 90

@unique
class MinimumCharge(IntEnum):
    minimum_charge = 25000

@unique
class TabchiTypes(StrEnum):
    pro = "Pro"
    manual = "Normal"

@unique
class SendOrForward(StrEnum):
    send = "SEND"
    forward = "FORWARD"

@unique
class Uptimes(IntEnum):
    one_month = 43200
