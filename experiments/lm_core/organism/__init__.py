"""The organism: a network of oscillators that learns cue -> action rules from reward alone. Start with README.md,
then organism.py."""
from .body import Body
from .organism import Organism, Response

__all__ = ["Body", "Organism", "Response"]
