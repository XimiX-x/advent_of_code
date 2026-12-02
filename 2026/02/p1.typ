#let input = read("input")

#let point = ("r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5)
#let compute_dist(pred, next) = {
  if pred == next {
    return 6
  }
  return calc.rem-euclid(point.at(next) - point.at(pred), 6)
}

#let pos = "r"
#let dist = 0
#for e in input {
  dist += compute_dist(pos, e)
  pos = e
}

#dist
