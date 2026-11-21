extras = set(globals()) + {'extras'}

def mean(values):
  return sum(values)/len(values)

def variance(values, mean=None):
  pass

def stddev(values, mean=None):
  pass

def stderror(values, mean=None):
  pass

__all__ = [k for k in globals() if k not in extras]
