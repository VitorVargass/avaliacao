[
  {
    $lookup: {
      from: "Montadoras",
      localField: "Montadora",
      foreignField: "Montadora",
      as: "r"
    }
  },
  { $unwind: "$r" },
  {
    $project: {
      _id: 0,
      Carro: 1,
      Cor: 1,
      Montadora: 1,
      Pais: "$r.Pais"
    }
  },

  /*Solucao 1.5 abaixo*/
  {
    $group: {
      _id: "$Pais",
      Carros: {
        $push: {
          Carro: "$Carro",
          Cor: "$Cor",
          Montadora: "$Montadora"
        }
      }
    }
  },
  { $project: {
    	_id: 0,
    Pais: "$_id",
    Carros: 1,
  	}
  },
]