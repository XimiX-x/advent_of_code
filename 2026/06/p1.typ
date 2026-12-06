#let input = read("input")

#let connexions = (:)
#for line in input.split("\n") {
  // [#line \ ]
  let cut = line.split("-")
  let start = cut.at(0)
  let end = cut.at(1).split(",")
  // [#start #end \ ]
  if not start in connexions {
    connexions.insert(start, ())
  }
  for e in end {
    connexions.at(start).push(e)
    if not e in connexions {
      connexions.insert(e, ())
    }
    connexions.at(e).push(start)
  }
}

// #connexions

#let size = int(calc.sqrt(connexions.keys().map(x => int(x)).len()))

// #size

#let grid = range(size).map(x => range(size).map(y => none))

// #grid

#for key in connexions.keys() {
  if connexions.at(key).len() == 2 {
    grid.at(0).at(0) = key
    grid.at(0).at(1) = connexions.at(key).at(0)
    grid.at(1).at(0) = connexions.at(key).at(1)
    break
  }
}

// #grid

#let diag = 1
#while diag < size -1 {
  for j in range(diag + 1) {
    if j == 0 {
      let v1 = grid.at(0).at(diag)
      let v2 = grid.at(1).at(diag -1)
      let common_neigh = none
      for k in connexions.at(v1) {
        if k in connexions.at(v2) {
          if k != grid.at(0).at(diag -1) {
            common_neigh = k
          }
        } else {
          grid.at(0).at(diag +1) = k
        }
      }
      grid.at(1).at(diag ) = common_neigh
    } else if j == diag {
      let v = grid.at(j).at(0)
      for k in connexions.at(v) {
        if k != grid.at(j -1).at(0) and k != grid.at(j).at(1) {
          grid.at(j+1).at(0) = k
          break
        }
      }
    } else {
      let v = grid.at(j).at(diag -j)
      for k in connexions.at(v) {
        if k != grid.at(j -1).at(diag -j) and k != grid.at(j).at(diag -j -1) and k != grid.at(j).at(diag -j +1) {
          grid.at(j+1).at(diag -j) = k
          break
        }
      }
    }
  }
  diag += 1
  // [#grid]
}

#grid.at(calc.quo(size, 2)).at(calc.quo(size, 2))
