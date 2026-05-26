import torch

print(torch.__version__)

# CREACIÓN DE TENSORES BÁSICOS
# Creamos un escalar (tensor de 0 dimensiones)
scalar = torch.tensor(7)
# Obtenemos el número de dimensiones del tensor (0 porque es un escalar)
dim = scalar.ndim
print(dim)

# Extraemos el valor numérico de un tensor escalar (solo funciona con un elemento)
itm = scalar.item()
print(itm)

# Creamos un vector (tensor de 1 dimensión)
vector = torch.tensor([7, 7])
print(vector)

# Obtenemos número de dimensiones y forma
dim_v = vector.ndim
print(dim_v)
shap = vector.shape
print(shap)

# Creamos una matriz (tensor de 2 dimensiones)
matriz = torch.tensor([[7, 8],
                      [9, 10]])
print(matriz)
# Verificamos dimensiones y forma
dim_m = matriz.ndim # Verificar número de dimensiones 
shap_m = matriz.shape # Verificar número de dimensiones
print(dim_m)
print(shap_m)

# Creamos un tensor 3D (tensor con 3 dimensiones)
Tensor = torch.tensor([[[1, 2, 3], 
                        [3,6 ,9],
                        [2, 4, 5]]])

print(Tensor)
dim_t = Tensor.ndim # Verificar el número de dimensiones para TENSOR 
shap_t = Tensor.shape# Verificar la forma del TENSOR 
print(dim_t)
print(shap_t)


# TENSORES ALEATORIOS Y PREDEFINIDOS


# Crea un tensor aleatorio de tamaño (3, 4)
random_tensor = torch.rand(size=(3, 4))
print(random_tensor, random_tensor.dtype)

# Crea un tensor aleatorio de tamaño (224, 224, 3) 
random_image_size_tensor = torch.rand(size=(224, 224, 3))
print(random_image_size_tensor.shape, random_image_size_tensor.ndim)

# Tensor lleno de ceros
zeros = torch.zeros(size=(3, 4))
print(zeros, zeros.dtype)

# Tensor lleno de unos
ones = torch.ones(size=(3,4))
print(ones, ones.dtype)

zero_to_ten_deprecated = torch.range(0, 10) #no recomendado
zero_to_ten = torch.arange(start=0, end=10, step=1) #recomendado, no incluye el ultimo digito indicado
print(zero_to_ten_deprecated, "\nrange no recomendado ")
print(zero_to_ten, "\narange recomendado")

# Crea un tensor de ceros del mismo tamaño que otro
ten_zeros = torch.zeros_like(input = zero_to_ten)
print(ten_zeros)


# TIPOS DE DATOS Y DISPOSITIVOS


# Crea un tensor de tipo float32 (por defecto)
float_32_tensor = torch.tensor([3.0, 6.0, 9.0],
                               dtype = None,
                               device = None,
                               requires_grad = False)
print(float_32_tensor.shape, float_32_tensor.dtype, float_32_tensor.device)

# Tensor con tipo float16 (menor precisión, más eficiente en GPU)
float_16_tensor = torch.tensor([3.0, 6.0, 9.0],
                               dtype =torch.float16)
print(float_16_tensor.dtype)


# OPERACIONES ARITMÉTICAS


# Crea un tensor aleatorio
some_tensor = torch.rand(3, 4)
print(some_tensor)
print(f"forma del tensor: {some_tensor.shape}")
print(f"tipo de datos del tensor: {some_tensor.dtype}")
print(f"el tensor del dispositivo se almacena en: {some_tensor.device}")

# Operaciones aritméticas básicas
tensor = torch.tensor([1, 2, 3])
print(tensor + 10)  # Suma escalar
print(tensor * 10)  # Multiplicacion escalar

# Los tensores no cambian a menos que se reasignen 
tensor = tensor - 10
print(tensor)

tensor = tensor + 10
print(tensor)

# Multiplicación de elementos
print(torch.multiply(tensor, 10))
print(tensor, "*", tensor)
print("es igual a: ", tensor * tensor)


# MULTIPLICACIÓN DE MATRICES


tensor = torch.tensor([1, 2, 3])
shap = tensor.shape
print(shap)

#multiplicacion de matrices elemento por elemento
print(tensor * tensor)

#multiplicacion de matrices (matmul)
Ma_Tr = torch.matmul(tensor, tensor)
print(Ma_Tr)

#tambien se puede usar el @ para la manipulacion de tensores (no recomendable)
print(tensor @ tensor)

value = 0 
for i in range(len(tensor)):
    value += tensor[i] * tensor[i]
print(value)

# MULTIPLICACIÓN ENTRE MATRICES 2D


# Las formas deben estar en la dirección correcta   
tensor_A = torch.tensor([[1, 2],
                         [3, 4],
                         [5, 6]], dtype = torch.float32)

tensor_B = torch.tensor([[7, 10],
                         [8, 11],
                         [9, 12]], dtype =torch.float32)

# No se pueden multiplicar directamente porque las dimensiones internas no coinciden
# (3x2) @ (3x2) -> Error
# Para que funcione, se transpone B

#rsp =torch.matmul(tensor_A, tensor_B) ## (esto generará un error)
#print(rsp) 
"""RuntimeError                              Traceback (most recent call last)
/home/daniel/code/pytorch/pytorch-course/pytorch-deep-learning/00_pytorch_fundamentals.ipynb Cell 75 in <cell line: 10>()
      <a href='vscode-notebook-cell://ssh-remote%2B7b22686f73744e616d65223a22544954414e2d525458227d/home/daniel/code/pytorch/pytorch-course/pytorch-deep-learning/00_pytorch_fundamentals.ipynb#Y134sdnNjb2RlLXJlbW90ZQ%3D%3D?line=1'>2</a> tensor_A = torch.tensor([[1, 2],
      <a href='vscode-notebook-cell://ssh-remote%2B7b22686f73744e616d65223a22544954414e2d525458227d/home/daniel/code/pytorch/pytorch-course/pytorch-deep-learning/00_pytorch_fundamentals.ipynb#Y134sdnNjb2RlLXJlbW90ZQ%3D%3D?line=2'>3</a>                          [3, 4],
      <a href='vscode-notebook-cell://ssh-remote%2B7b22686f73744e616d65223a22544954414e2d525458227d/home/daniel/code/pytorch/pytorch-course/pytorch-deep-learning/00_pytorch_fundamentals.ipynb#Y134sdnNjb2RlLXJlbW90ZQ%3D%3D?line=3'>4</a>                          [5, 6]], dtype=torch.float32)
      <a href='vscode-notebook-cell://ssh-remote%2B7b22686f73744e616d65223a22544954414e2d525458227d/home/daniel/code/pytorch/pytorch-course/pytorch-deep-learning/00_pytorch_fundamentals.ipynb#Y134sdnNjb2RlLXJlbW90ZQ%3D%3D?line=5'>6</a> tensor_B = torch.tensor([[7, 10],
      <a href='vscode-notebook-cell://ssh-remote%2B7b22686f73744e616d65223a22544954414e2d525458227d/home/daniel/code/pytorch/pytorch-course/pytorch-deep-learning/00_pytorch_fundamentals.ipynb#Y134sdnNjb2RlLXJlbW90ZQ%3D%3D?line=6'>7</a>                          [8, 11], 
      <a href='vscode-notebook-cell://ssh-remote%2B7b22686f73744e616d65223a22544954414e2d525458227d/home/daniel/code/pytorch/pytorch-course/pytorch-deep-learning/00_pytorch_fundamentals.ipynb#Y134sdnNjb2RlLXJlbW90ZQ%3D%3D?line=7'>8</a>                          [9, 12]], dtype=torch.float32)
---> <a href='vscode-notebook-cell://ssh-remote%2B7b22686f73744e616d65223a22544954414e2d525458227d/home/daniel/code/pytorch/pytorch-course/pytorch-deep-learning/00_pytorch_fundamentals.ipynb#Y134sdnNjb2RlLXJlbW90ZQ%3D%3D?line=9'>10</a> torch.matmul(tensor_A, tensor_B)

RuntimeError: mat1 and mat2 shapes cannot be multiplied (3x2 and 3x2)
"""
print(tensor_A)
print(tensor_B.T)

# La operación funciona cuando tensor_B está transpuesto
print(f"formas originales: tensor_A {tensor_A.shape} , tensor_B {tensor_B.shape} \n")
print(f"Nuevas formas: tensor_A {tensor_A.shape}(igual que arriba) tensor_B.T {tensor_B.T.shape} \n")
print(f"multiplicado: {tensor_A.shape} * {tensor_B.T.shape} <- las dimensiones internas coinciden")
print(f"salida: \n")

# Multiplicación válida
salida = torch.matmul(tensor_A, tensor_B.T)
print(salida)
print(f" \n forma de salida {salida.shape}")

# torch.mm es un atajo para matmul 
print(torch.mm(tensor_A, tensor_B.T))
#puedes verificar de forma visual los procedimientos en esta pagina http://matrixmultiplication.xyz/


# CAPA LINEAL DE RED NEURONAL


# Dado que la capa lineal comienza con una matriz de pesos aleatorios, hagámosla reproducible (más sobre esto más adelante)

# Fijamos una semilla aleatoria para reproducibilidad
torch.manual_seed(42) # Esto usa la multiplicación de matrices 

# Capa lineal: realiza una transformación (xW + b)
linear = torch.nn.Linear(in_features = 2, # in_features = coincide con la dimensión interna de la entrada.
                         out_features = 6)# out_features = describe el valor externo.
x = tensor_A
output = linear(x)
print(f"forma: {x.shape} \n")
print(f"salida: \n{output}\n\nforma de salida:{output.shape}")


# ESTADÍSTICAS Y REDUCCIONES


x = torch.arange(0, 100, 10)
print(x)

# Operaciones estadísticas básicas
print(f"min: {x.min()}")
print(f"max: {x.max()}")
# print(f"Media: {x.mean()}") # esto generará un error
print(f"media:{x.type(torch.float32).mean()}") # no funcionará sin el tipo de dato float
print(f"suma: {x.sum()}")

"""Es posible que encuentre algunos métodos como torch.mean()requerir que los tensores estén en torch.float32(el más común)
u otro tipo de datos específico, de lo contrario la operación fallará.
"""


# CONVERSIÓN DE TIPOS


tensor = torch.arange(10, 100, 10)
print(f"tensor: {tensor}")

# Devuelve el índice de los valores máximo y mínimo 
print (f"Índice donde ocurre el valor máximo: {tensor.argmax()} " ) 
print (f"Índice donde ocurre el valor mínimo: {tensor.argmin()} " )

tensor = torch.arange(10.,100.,10.)
print(tensor.dtype)

# Convertimos tipos de datos
tensor_float16 = tensor.type(torch.float16)
print(tensor_float16)

tensor_int8 = tensor.type(torch.int8)
print(tensor_int8)


# REFORMA Y MANIPULACIÓN DE TENSORES


x = torch.arange(1.,8.)
print(x,x.shape)

# reshape: cambia la forma del tensor (crea una copia)
x_reshaped = x.reshape(1,7)
print(x_reshaped, x_reshaped.shape)

# view: cambia la forma compartiendo memoria (no crea copia)
z = x.view(1,7)
print(z,z.shape)

# Cambiar un valor en 'z' también afecta a 'x' por que comparten la memoria
z[:,0] = 5
print(z,x)

# stack: apila tensores en una nueva dimensión
x_stacked = torch.stack([x,x,x,x], dim = 0)
print(x_stacked)

print(f"Tensor anterior: {x_reshaped}")
print(f"Forma anterior: {x_reshaped.shape}")

#Eliminar dimension extra de x_reshaped
x_squeezed = x_reshaped.squeeze()
print(f"\n Nuevo tensor {x_squeezed}")
print(f"Nueva forma: {x_squeezed.shape}")

print(f"Tensor anterior: {x_squeezed}")
print(f"Forma anterior: {x_squeezed.shape}")

## Agrega una dimensión extra con unsqueeze 
x_unsqueezed = x_squeezed.unsqueeze(dim = 0)
print(f"\n Nuevo tensor {x_unsqueezed}")
print(f"Nueva forma: {x_unsqueezed.shape}")
