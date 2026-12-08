import unittest
from unittest.mock import Mock

from sistema_pedidos import Estoque, EmailService, Pedido

class TestSistema(unittest.TestCase):
    def setUp(self):
        self.estoque = Estoque()
        self.email_service = Mock()
        self.email_service.enviar.return_value = True
        self.pedido = Pedido(
            self.estoque,
            self.email_service
        )

    def tearDown(self):
        self.estoque = None
        self.email_service = None
        self.pedido = None


#T1
    def test_buscar_produto_existente(self):
        produto = self.estoque.buscar(1)

        self.assertEqual(produto["nome"], "Notebook")
        self.assertEqual(produto["preco"], 3000.00)
#T2
    def test_buscar_produto_inexistente(self):
        with self.assertRaises(ValueError):
            self.estoque.buscar(999)
#T3
    def test_baixar_estoque(self):
        resultado = self.estoque.baixar(2, 5)

        self.assertTrue(resultado)
        self.assertEqual(self.estoque.buscar(2)["estoque"], 15)
#T4
    def test_baixar_estoque_total(self):
            resultado = self.estoque.baixar(2, 20)
    
            self.assertTrue(resultado)
            self.assertEqual(self.estoque.buscar(2)["estoque"], 0)
#T5
    def test_baixar_acima_estoque(self):
        with self.assertRaises(ValueError):
            resultado = self.estoque.baixar(2, 21)
#T6
    def test_adicionar_item(self):
        self.pedido.adicionar_item(2, 2)

        self.assertEqual(len(self.pedido.itens), 1)
        self.assertEqual(self.pedido.itens[0]["produto_id"], 2)
        self.assertEqual(self.pedido.itens[0]["quantidade"], 2)
        self.assertEqual(self.pedido.itens[0]["preco"], 100.00)
#T7
    def test_adicionar_item_zero(self):
        with self.assertRaises(ValueError):
            self.pedido.adicionar_item(2, 0)
#T8
    def test_adicionar_item_negativo(self):
        with self.assertRaises(ValueError):
            self.pedido.adicionar_item(2, -1)
#T9
    def test_adicionar_item_acima_estoque(self):
        with self.assertRaises(ValueError):
            self.pedido.adicionar_item(2, 21)
#T10
    def test_subtotal_pedido_vazio(self):
        resultado = self.pedido.calcular_subtotal()

        self.assertEqual(resultado, 0)
#T11
    def test_subtotal_um_item(self):
        self.pedido.adicionar_item(2, 2)
        resultado = self.pedido.calcular_subtotal()
        self.assertEqual(resultado, 200.00)
#T12 
    def test_subtotal_varios_itens(self):
        self.pedido.adicionar_item(1, 1)
        self.pedido.adicionar_item(2, 1)
        self.pedido.adicionar_item(3, 1)
        self.pedido.adicionar_item(4, 1)
        resultado = self.pedido.calcular_subtotal()
        self.assertEqual(resultado, 3450.00)
#T13
    def test_desconto_cupom_10(self):
        self.pedido.adicionar_item(2, 2)
        desconto = self.pedido.calcular_desconto("DESCONTO10")
        self.assertEqual(desconto, 20.00)
#T14
    def test_desconto_500(self):
        self.pedido.adicionar_item(2, 5)
        desconto = self.pedido.calcular_desconto()
        self.assertEqual(desconto, 25.00)
#T15
    def test_desconto_400(self):
        self.pedido.adicionar_item(2, 4)
        desconto = self.pedido.calcular_desconto()
        self.assertEqual(desconto, 0)
#T16
    def test_desconto_550(self):
        self.pedido.adicionar_item(2, 4)
        self.pedido.adicionar_item(4, 1)
        desconto = self.pedido.calcular_desconto("DESCONTO10")
        self.assertEqual(desconto, 55.00)
#T17
    def test_frete_distancia_negativa(self):
        with self.assertRaises(ValueError):
            self.pedido.calcular_frete(-1)
#T18
    def test_frete_distancia_10_km(self):
        self.pedido.adicionar_item(4, 1)
        frete = self.pedido.calcular_frete(10)
        self.assertEqual(frete, 15)
#T19 
    def test_frete_distancia_30_km(self):
        self.pedido.adicionar_item(4, 1)
        frete = self.pedido.calcular_frete(30)
        self.assertEqual(frete, 30)
#T20
    def test_frete_maior_30_km(self):
        self.pedido.adicionar_item(4, 1)
        frete = self.pedido.calcular_frete(31)
        self.assertEqual(frete, 50)
#T21 
    def test_frete_gratis_subtotal_300(self):
        self.pedido.adicionar_item(4, 2)
        frete = self.pedido.calcular_frete(100)
        self.assertEqual(frete, 0)
#T22
    def test_calcular_total(self):
        self.pedido.adicionar_item(3, 1)
        resultado = self.pedido.calcular_total(
            distancia = 10,
            cupom = "DESCONTO10"
        )
        self.assertEqual(resultado, 195.00)
#T23
    def test_finalizar_pedido_vazio(self):
        with self.assertRaises(ValueError):
            self.pedido.finalizar(
                "cliente@email.com",
                10
            )
#T24
    def test_finalizar_pedido(self):
        self.pedido.adicionar_item(2, 1)
        resultado = self.pedido.finalizar(
            "cliente@email.com",
            10
        )
        self.assertEqual(resultado["status"], "confirmado")
        self.assertEqual(resultado["total"], 115.00)
#T25
    def test_finalizar_envia_email(self):
        self.pedido.adicionar_item(2, 1)

        self.pedido.finalizar(
            "cliente@email.com",
            10
        )
        self.email_service.enviar.assert_called_once_with(
            "cliente@email.com",
            "Pedido confirmado",
            "Total do pedido: R$ 115.00"
        )
#T26 = DEFEITO
#    def test_baixar_quantidade_negativa(self):
#        with self.assertRaises(ValueError):
#            self.estoque.baixar(2, -1)


if __name__ == "__main__":
    unittest.main()