def _mean(values, m):
  return mean(values) if m is None else m

extras = set(globals()) + {'extras'}

def mean(values):
  return sum(values)/len(values)

def variance(values, mean=None):
  mean = _mean(mean)
  return sum((x - mean)**2 for x in values) / (len(values) - 1)

def stddev(values, mean=None):
  return variance(values, mean)**0.5

def stderror(values, mean=None):
  mean = _mean(mean)
  return stddev(values, mean) / (len(values)**0.5)

def error(exp, theo):
  return (exp - theo) / theo * 100

__all__ = [k for k in globals() if k not in extras]
