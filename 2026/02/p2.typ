#let input = read("input")

#let point = ("r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5)
#let compute_dist(pred, next) = {
  if pred == next {
    return 6
  }
  return calc.rem-euclid(point.at(next) - point.at(pred), 6)
}

#let occ = ("r" : 0, "o" : 0, "y" : 0, "g" : 0, "b" : 0, "v" : 0)

#for e in input {
  occ.at(e) = occ.at(e) + 1
}

#let waypoints = occ.keys().filter(x => occ.at(x) > 0 and x != "r")
#let dist = 6*occ.at("r")
#let pos = "r"

#for e in waypoints.rev() {
  dist += compute_dist(pos, e) + 6*(occ.at(e)-1)
  pos = e
}

#dist
