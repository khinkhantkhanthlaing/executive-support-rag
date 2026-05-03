# Shared types and schemas for backend/frontend

from enum import Enum

class Priority(str, Enum):
    P1 = 'P1'
    P2 = 'P2'
    P3 = 'P3'

class CustomerTier(str, Enum):
    ENTERPRISE = 'Enterprise'
    BUSINESS = 'Business'
    INDIVIDUAL = 'Individual'
