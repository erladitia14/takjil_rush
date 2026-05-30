"""
managers/customer_manager.py — Handles customer spawning and lifecycle
"""
import random
from constants import (
    CUSTOMER_SPAWN_INTERVAL, MAX_ACTIVE_CUSTOMERS, CUSTOMER_POSITIONS
)
from entities.customer import Customer


class CustomerManager:
    """
    Manages the pool of active customers.
    Spawns them at set positions and removes them when done.
    """

    def __init__(self):
        self.active_customers: list[Customer] = []
        self.spawn_timer: float = 0.0
        self.spawn_interval: float = CUSTOMER_SPAWN_INTERVAL
        self._occupied_positions: list[bool] = [False] * len(CUSTOMER_POSITIONS)

    # ------------------------------------------------------------------
    def update(self, delta_time: float) -> list[Customer]:
        """
        Update all customers. Returns list of customers who left (for life deduction).
        Customers are removed from active list if they are gone.
        """
        departed = []
        still_waiting = []
        for customer in self.active_customers:
            customer.update(delta_time)
            if customer.is_gone():
                departed.append(customer)
                # Free the position slot
                for i, pos in enumerate(CUSTOMER_POSITIONS):
                    if abs(customer.center_x - pos[0]) < 5:
                        self._occupied_positions[i] = False
                        break
            else:
                still_waiting.append(customer)
        self.active_customers = still_waiting

        # Spawn timer
        self.spawn_timer += delta_time
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0.0
            self.spawn_customer()

        return departed

    # ------------------------------------------------------------------
    def spawn_customer(self):
        """Spawn a new customer at a free position if slots available."""
        if len(self.active_customers) >= MAX_ACTIVE_CUSTOMERS:
            return

        # Find a free position
        free_slots = [i for i, occ in enumerate(self._occupied_positions) if not occ]
        if not free_slots:
            return

        slot = random.choice(free_slots)
        self._occupied_positions[slot] = True
        x, y = CUSTOMER_POSITIONS[slot]
        customer = Customer(x, y)
        self.active_customers.append(customer)

    # ------------------------------------------------------------------
    def remove_customer(self, customer: Customer):
        """Forcefully remove a customer (after being served)."""
        if customer in self.active_customers:
            customer.served = True
            # Will be cleaned up on next update call, but also remove now:
            self.active_customers.remove(customer)
            for i, pos in enumerate(CUSTOMER_POSITIONS):
                if abs(customer.center_x - pos[0]) < 5:
                    self._occupied_positions[i] = False
                    break
