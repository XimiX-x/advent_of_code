#let prod_scal(A, lambda) = {
  return A.map(x => x.map(y => y*lambda))
}

#let prod_mat(A, B) = {
  let res = range(A.len()).map(x => range(B.at(0).len()).map(y => ()))
  for i in range(res.len()) {
    for j in range(res.at(i).len()) {
      let index = 0
      for ki in range(A.len()) {
        let ai = A.at(i).at(ki)
        let bj = B.at(ki).at(j)
        index += ai * bj
      }
      res.at(i).at(j) = index
    }
  }
  return res
}

#let mat_2_inv(A) = {
  let det = A.at(0).at(0)*A.at(1).at(1) - A.at(0).at(1)*A.at(1).at(0)
  let B = ((A.at(1).at(1), -A.at(0).at(1)), (-A.at(1).at(0), A.at(0).at(0)))
  return prod_scal(B, 1/det)
}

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

#let size = int(calc.sqrt(connexions.keys().len()))

// #size

#let grid = range(size).map(x => range(size).map(y => none))

// #grid

#let coord = (:)
#let ids = ("1", "2", "3", "2026")
#for key in connexions.keys() {
  if connexions.at(key).len() == 2 {
    grid.at(0).at(0) = key
    grid.at(0).at(1) = connexions.at(key).at(0)
    grid.at(1).at(0) = connexions.at(key).at(1)

    if key in (ids) {
      coord.insert(key, (0, 0))
    }
    if connexions.at(key).at(0) in (ids) {
      coord.insert(connexions.at(key).at(0), (0, 1))
    }
    if connexions.at(key).at(1) in (ids) {
      coord.insert(connexions.at(key).at(1), (1, 0))
    }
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
            if k in ids {
              coord.insert(k, (1, diag))
            }
          }
        } else {
          grid.at(0).at(diag +1) = k
          if k in ids {
            coord.insert(k, (0, diag+1))
          }
        }
      }
      grid.at(1).at(diag) = common_neigh
    } else if j == diag {
      let v = grid.at(j).at(0)
      for k in connexions.at(v) {
        if k != grid.at(j -1).at(0) and k != grid.at(j).at(1) {
          grid.at(j+1).at(0) = k
          if k in ids {
            coord.insert(k, (j+1, 0))
          }
          break
        }
      }
    } else {
      let v = grid.at(j).at(diag -j)
      for k in connexions.at(v) {
        if k != grid.at(j -1).at(diag -j) and k != grid.at(j).at(diag -j -1) and k != grid.at(j).at(diag -j +1) {
          grid.at(j+1).at(diag -j) = k
          if k in ids {
            coord.insert(k, (j+1, diag -j))
          }
          break
        }
      }
    }
  }
  diag += 1
  // [#grid]
}

#while diag < 2* size -2 {
  for j in range(2*size - diag -2) {
    if j == 0 {
      let v1 = grid.at(diag - size +1).at(-1)
      let v2 = grid.at(diag - size +2).at(-2)
      for k in connexions.at(v1) {
        if k in connexions.at(v2) {
          if k != grid.at(diag -size +1).at(-2) {
            grid.at(diag - size +2).at(-1) = k
            if k in ids {
              coord.insert(k, (diag - size +2, size -1))
            }
            break
          }
        }
      }
    } else {
      let v = grid.at(diag -size +1 +j).at(-j -1)
      for k in connexions.at(v) {
        if k != grid.at(diag -size +j).at(-j -1) and k != grid.at(diag -size +1 +j).at(-j -2) and k != grid.at(diag -size +1 +j).at(-j) {
          grid.at(diag -size +j +2).at(-j -1) = k
          if k in ids {
            coord.insert(k, (diag - size +j +2, size -j -1))
          }
          break
        }
      }
    }
  }
  diag += 1
  // [#grid \ ]
}

// #coord


#let known_coord = ("1" : (47, 30), "2" : (29, 59), "3" : (56, 35))

#let A = (
          (known_coord.at("1").at(0) - known_coord.at("2").at(0), known_coord.at("1").at(0) - known_coord.at("3").at(0)),
          (known_coord.at("1").at(1) - known_coord.at("2").at(1), known_coord.at("1").at(1) - known_coord.at("3").at(1)),
         )

#let B = (
          (coord.at("1").at(0) - coord.at("2").at(0), coord.at("1").at(0) - coord.at("3").at(0)),
          (coord.at("1").at(1) - coord.at("2").at(1), coord.at("1").at(1) - coord.at("3").at(1)),
         )

// #known_coord

// #grid

#let X = prod_mat(A, mat_2_inv(B))
// #X

// #prod_mat(X, B)

#let dx = coord.at(ids.at(-1)).at(0) - coord.at("1").at(0)
#let dy = coord.at(ids.at(-1)).at(1) - coord.at("1").at(1)

// #dx
// #dy

#(known_coord.at("1").at(0) + X.at(0).at(0)*dx + X.at(0).at(1)*dy, known_coord.at("1").at(1) + X.at(1).at(0)*dx + X.at(1).at(1)*dy)
