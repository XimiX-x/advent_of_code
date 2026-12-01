#let input = read("input")

#let occ = (:)
#for id in input.split("\n") {
  if id.len() > 0 {
    if id in occ {
      occ.at(id) = occ.at(id) + 1
    } else {
      occ.insert(id, 1)
    }
  }
}

#let sorted_keys = occ.keys().sorted(by : (l, r) => occ.at(l) >= occ.at(r))


#let res = int(sorted_keys.at(0)) * int(sorted_keys.at(1)) * int(sorted_keys.at(2))

#res

// In one line just for fun, even though it's ugly
#(read("input").split("\n").map(x => (x, read("input").split("\n").filter(e => e == x).len())).to-dict()).keys().sorted(by : (l, r) => (read("input").split("\n").map(x => (x, read("input").split("\n").filter(e => e == x).len())).to-dict()).at(l) >= (read("input").split("\n").map(x => (x, read("input").split("\n").filter(e => e == x).len())).to-dict()).at(r)).slice(0, 3).fold(1, (acc, e) => int(acc) * int(e))
