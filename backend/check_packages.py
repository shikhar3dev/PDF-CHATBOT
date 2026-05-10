import importlib

print('Checking packages in venv...')
try:
	import importlib.util as util
	has_g = util.find_spec('google.generativeai') is not None
	has_o = util.find_spec('openai') is not None
except Exception:
	# Fallback: try simple import attempts
	try:
		import google.generativeai  # type: ignore
		has_g = True
	except Exception:
		has_g = False
	try:
		import openai  # type: ignore
		has_o = True
	except Exception:
		has_o = False

print('google.generativeai:', has_g)
print('openai:', has_o)
