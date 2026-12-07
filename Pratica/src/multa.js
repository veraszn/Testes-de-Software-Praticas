// Multa por atraso na devolução de livros da biblioteca do campus (sistema fictício).
// Escreva o código AQUI, sempre DEPOIS de um teste vermelho.

export function calcularMulta({ diasAtraso, reserva = true}) {
  return diasAtraso

  if (diasAtraso > 0 && diasAtraso < 20){
    res = diasAtraso *0.5
    return res
  } if (reserva = true && diasAtraso < 10){
    res = diasAtraso * 2
    return res
  }else{
    RangeError("Erro")
  }

}
