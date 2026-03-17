# tratamento-dados-pluviometricos-sistema-alerta-rio
Esse repositório realiza o tratamento de dados do Sistema de Alertas Rio. 

## Sumário
1. [Descrição](#Descrição)
2. [Uso](#Uso)
3. [Instalação](#Instalação)


## Descrição
Este script realiza a unficação em um arquivo csv dos [dados pluviométricos do Sistema Alerta Rio da Prefeitura do Rio de Janeiro](https://www.sistema-alerta-rio.com.br/download/dados-pluviometricos/). Esses dados são baixados como arquivos de texto (txt) por mês e ano. O arquivo gerado no final do programa `chuva_completa.csv` com os dados de todos os meses e locais que foram baixados e processados.

## Uso
Na pasta desse repositório, crie uma pasta `DadosPluviometricos` e coloque os dados baixados em .txt sem alterar os nomes dos arquivos. No seu compilador de preferência, execute o arquivo `alerta_rio_csv.py`, espere um aviso de "✅ aaaaaaaaaaaaaaaaaa!".  

## Instalação
Os arquivos .txt são para serem utilizados dentro do [ArcGIS](https://www.arcgis.com/index.html) e os .py em um compilador Python, como explicado no [mapa mental](#Uso).
É recomendado criar um ambiente virtual a partir do ArcGIS no seu compilador para fazer as intealações das bibliotecas necessárias.

Para utilizar os scripts é necessária a instalação das bibliotecas Python:

* **geopy**: Para acessar serviços de geocodificação de diversos provedores (ArcGIS, neste caso) e calcular distâncias geodésicas.
* **pandas**: Para manipulação e análise de dados tabulares.
* **time**: Para gerenciar intervalos de tempo e pausas (sleep) entre requisições de APIs, evitando bloqueios.
* **numpy**: Para suporte a arrays multidimensionais e funções matemáticas de alto nível, utilizada na manipulação de valores nulos (NaN).

Se necessário, coloque o seguinte comando no terminal:
`pip install pandas geopy time numpy`
