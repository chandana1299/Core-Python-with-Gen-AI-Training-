"""Python decorators: explanation, context, constraints, and examples.

A decorator is a callable that takes a function (or class) and returns a
replacement. The ``@decorator`` syntax is shorthand for
``function = decorator(function)``. Decorators are useful for shared behavior
such as logging, validation, or caching while keeping that behavior separate
from the function's main task.

Constraints and good practice:
* Return a callable if the decorated name is expected to remain callable.
* A wrapper using ``*args`` and ``**kwargs`` can forward different arguments.
* A wrapper may change behavior or return values. ``functools.wraps`` preserves
  metadata such as the original function's name and docstring.
* Decoration runs when the definition is executed. In stacked decorators, the
  decorator nearest the function is applied first.
* Use decorators for clear, reusable behavior; too many layers can obscure what
  a function does.

Example 1 prints a message before calling a function. Example 2 uppercases its
returned string.
"""

from functools import wraps
from logging import root


def announce(function):
	"""Print a message before calling the decorated function."""

	@wraps(function)
	def wrapper(*args, **kwargs):
		print(f"Calling {function.__name__}")
		return function(*args, **kwargs)

	return wrapper


@announce
def greet(name):
	return f"Hello, {name}!"


def uppercase_result(function):
	"""Convert the decorated function's returned string to uppercase."""

	@wraps(function)
	def wrapper(*args, **kwargs):
		return function(*args, **kwargs).upper()

	return wrapper


@uppercase_result
def welcome(name):
	return f"Welcome, {name}!"


if __name__ == "__main__":
	print(greet("Ada"))
	print(welcome("Ada"))




def f1(function):
	@wraps(function)
	def wrapper(*args, **kwargs):
		print("Decorator f1 applied")
		return function(*args, **kwargs)
	return wrapper

#@f1(root.url)
#def app2():
#  print("This is App2 features")

#app2()
