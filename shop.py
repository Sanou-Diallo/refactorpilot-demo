"""Prices of a small shop. The rules come from a YAML file."""

import humanize
import yaml


def load_rules(text):
    """The rules by name, for example ``sale: amount * 0.9``."""
    return yaml.load(text, Loader=yaml.Loader)


def price(rule, amount):
    """What a customer pays, after a rule."""
    return eval(rule, {"amount": amount})


def label(value):
    """The price as it is shown."""
    return f"{humanize.intcomma(value, 2)} EUR"
