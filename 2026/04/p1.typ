#let input = read("input")

#let compute_seq(barcode) = {
  // [#barcode \ ]
  let col_index = ("r" : (), "o" : (), "y" : (), "g" : (), "b" : (), "v" : ())
  for (i, elem) in barcode.clusters().enumerate() {
    if elem != "?" {
      col_index.at(elem).push(i)
    }
  }
  let letters = col_index.keys().filter(x => col_index.at(x).len() > 0)
  let size_pattern = letters.len()
  if size_pattern <= 1 {
    return 1
  }
  let failed = true
  while failed and size_pattern < barcode.len() {
    failed = false
    let seq = range(size_pattern).map(_ => "?")
    for key in letters {
      for index in col_index.at(key) {
        let new_pos = calc.rem(index, size_pattern)
        let new = seq.at(new_pos) == "?"
        if not new and seq.at(new_pos) != key {
          failed = true
          break
        } else if new {
          seq.at(new_pos) = key
        }
      }
      if failed {
        break
      }
    }
    if failed {
      size_pattern += 1
    }
  }
  return size_pattern
}

#let res = 0
#for line in input.split("\n") {
  let temp = compute_seq(line)
  res += temp
}

#res
