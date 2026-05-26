import torch

print(torch.__version__)

scalar = torch.tensor(7)
dim = scalar.ndim
print(dim)

# Get the Python number within a tensor (only works with one-element tensors)
itm = scalar.item()
print(itm)

vector = torch.tensor([7, 7])
print(vector)

dim_v = vector.ndim
print(dim_v)
shap = vector.shape
print(shap)

matriz = torch.tensor([[7, 8],
                      [9, 10]])
print(matriz)
dim_m = matriz.ndim # Verificar número de dimensiones 
shap_m = matriz.shape
print(dim_m)
print(shap_m)

Tensor = torch.tensor([[[1, 2, 3], 
                        [3,6 ,9],
                        [2, 4, 5]]])

print(Tensor)
dim_t = Tensor.ndim # Verificar el número de dimensiones para TENSOR 
shap_t = Tensor.shape# Verificar la forma del TENSOR 
print(dim_t)
print(shap_t)

# Crea un tensor aleatorio de tamaño (3, 4)
random_tensor = torch.rand(size=(3, 4))
print(random_tensor, random_tensor.dtype)

# Crea un tensor aleatorio de tamaño (224, 224, 3) 
random_image_size_tensor = torch.rand(size=(224, 224, 3))
print(random_image_size_tensor.shape, random_image_size_tensor.ndim)
zeros = torch.zeros(size=(3, 4))
print(zeros, zeros.dtype)

ones = torch.ones(size=(3,4))
print(ones, ones.dtype)

zero_to_ten_deprecated = torch.range(0, 10) #no recomendado
zero_to_ten = torch.arange(start=0, end=10, step=1) #recomendado, no incluye el ultimodigito indicao
print(zero_to_ten_deprecated, "\nrange no recomendado ")
print(zero_to_ten, "\narange recomendado")

ten_zeros = torch.zeros_like(input = zero_to_ten)
print(ten_zeros)

float_32_tensor = torch.tensor([3.0, 6.0, 9.0],
                               dtype = None,
                               device = None,
                               requires_grad = False)
print(float_32_tensor.shape, float_32_tensor.dtype, float_32_tensor.device)

float_16_tensor = torch.tensor([3.0, 6.0, 9.0],
                               dtype =torch.float16)
print(float_16_tensor.dtype)

some_tensor = torch.rand(3, 4)
print(some_tensor)
print(f"forma del tensor: {some_tensor.shape}")
print(f"tipo de datos del tensor: {some_tensor.dtype}")
print(f"el tensor del dispositivo se almacena en: {some_tensor.device}")

tensor = torch.tensor([1, 2, 3])
print(tensor + 10)
print(tensor * 10)
# Los tensores no cambian a menos que se reasignen 

tensor = tensor - 10
print(tensor)

tensor = tensor + 10
print(tensor)

print(torch.multiply(tensor, 10))
print(tensor, "*", tensor)
print("es igual a: ", tensor * tensor)

tensor = torch.tensor([1, 2, 3])
shap = tensor.shape
print(shap)

#multiplicacion de matrices elemento por elemento
print(tensor * tensor)

#multiplicacion de matrices
Ma_Tr = torch.matmul(tensor, tensor)
print(Ma_Tr)

#tambien se puede usar el @ para la manipulacion de tensores (no recomendable)
print(tensor @ tensor)

value = 0 
for i in range(len(tensor)):
    value += tensor[i] * tensor[i]
print(value)

# Las formas deben estar en la dirección correcta   
tensor_A = torch.tensor([[1, 2],
                         [3, 4],
                         [5, 6]], dtype = torch.float32)

tensor_B = torch.tensor([[7, 10],
                         [8, 11],
                         [9, 12]], dtype =torch.float32)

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
salida = torch.matmul(tensor_A, tensor_B.T)
print(salida)
print(f" \n forma de salida {salida.shape}")
# torch.mm es un atajo para matmul 
print(torch.mm(tensor_A, tensor_B.T))
#puedes verificar de forma visual los procedimientos en esta pagina http://matrixmultiplication.xyz/

# Dado que la capa lineal comienza con una matriz de pesos aleatorios, hagámosla reproducible (más sobre esto más adelante)
torch.manual_seed(42) # Esto usa la multiplicación de matrices 
linear = torch.nn.Linear(in_features = 2, # in_features = coincide con la dimensión interna de la entrada.
                         out_features = 6)# out_features = describe el valor externo.
x = tensor_A
output = linear(x)
print(f"forma: {x.shape} \n")
print(f"salida: \n{output}\n\nforma de salida:{output.shape}")

x = torch.arange(0, 100, 10)
print(x)

print(f"min: {x.min()}")
print(f"max: {x.max()}")
# print(f"Media: {x.mean()}") # esto generará un error
print(f"media:{x.type(torch.float32).mean()}") # no funcionará sin el tipo de dato float
print(f"suma: {x.sum()}")

"""Es posible que encuentre algunos métodos como torch.mean()requerir que los tensores estén en torch.float32(el más común)
u otro tipo de datos específico, de lo contrario la operación fallará.
"""

tensor = torch.arange(10, 100, 10)
print(f"tensor: {tensor}")
# Devuelve el índice de los valores máximo y mínimo 
print (f"Índice donde ocurre el valor máximo: {tensor.argmax()} " ) 
print (f"Índice donde ocurre el valor mínimo: {tensor.argmin()} " )

# Crea un tensor y verifica su tipo de dato 
tensor = torch.arange(10., 100., 10.) 
print(tensor.dtype)

# Crea un tensor float16 
tensor_float16 = tensor.type(torch.float16)
print(tensor_float16)

# Crea un tensor int8 
tensor_int8  =  tensor . type ( torch . int8 ) 
tensor_int8

"""
Los diferentes tipos de datos pueden resultar confusos al principio. 
Piénselo así: cuanto menor sea el número (p. ej., 32, 16, 8), menos preciso será el almacenamiento del valor por parte de una computadora. 
Y con una menor cantidad de almacenamiento, esto generalmente resulta en un cálculo más rápido y un modelo general más pequeño. 
Las redes neuronales móviles suelen operar con enteros de 8 bits, más pequeños y rápidos de ejecutar, pero menos precisos que sus contrapartes float32.
"""

x = torch.arange ( 1. , 8. ) 
print(x , x.shape )

# Agregar una dimensión extra 
x_reshaped  =  x.reshape ( 1 ,  7 ) 
x_reshaped, x_reshaped.shape

# Cambiar vista (mantiene los mismos datos que el original pero cambia la vista) 
z  =  x.view ( 1 ,  7 ) 
print(z ,  z.shape)

# Cambiar z cambia x 
z [:, 0]  =  5 
print(z, x)

# Apila tensores uno encima del otro 
x_stacked  =  torch.stack([ x ,  x ,  x ,  x ],  dim = 0 )  # intenta cambiar dim a dim=1 y mira qué sucede 
print(x_stacked)

print (f"Tensor anterior: { x_reshaped } " ) 
print (f"Forma anterior: { x_reshaped.shape } " ) 

# Eliminar dimensión extra de x_reshaped 
x_squeezed  =  x_reshaped.squeeze () 
print (f" \n Nuevo tensor: { x_squeezed } " ) 
print (f"Nueva forma: { x_squeezed.shape } " )


print (f"Tensor anterior: { x_squeezed } " ) 
print (f"Forma anterior: { x_squeezed.shape } " ) 

## Agrega una dimensión extra con unsqueeze 
x_unsqueezed  =  x_squeezed.unsqueeze ( dim = 0 ) 
print (f" \n Nuevo tensor: { x_unsqueezed } " ) 
print (f"Nueva forma: { x_unsqueezed.shape } " )


# Crea un tensor con una forma específica 
x_original  =  torch.rand ( size = ( 224 ,  224 ,  3 )) 

# Permuta el tensor original para reorganizar el orden de los ejes 
x_permuted  =  x_original.permute( 2 ,  0 ,  1 )  # desplaza el eje 0->1, 1->2, 2->0 

print (f"Forma anterior: { x_original.shape } " ) 
print (f"Nueva forma: { x_permuted.shape } " )

x = torch.arange ( 1 , 10 ).reshape ( 1 , 3 , 3 )
print(x , x . shape)

# Vamos a indexar corchete por corchete 
print (f"Primer corchete: \n { x [ 0 ] } " )  
print (f"Segundo corchete: { x [ 0 ][ 0 ] } " )  
print (f"Tercer corchete: { x [ 0 ][ 0 ][ 0 ] } " )

# Obtener todos los valores de la dimensión 0 y el índice 0 de la dimensión 1 
print(x [:,  0 ])
# Obtener todos los valores de las dimensiones 0 y 1, pero solo el índice 1 de la segunda dimensión 
print(x [:,  :,  1 ])
# Obtener todos los valores de la dimensión 0 pero solo el valor del índice 1 de la primera y segunda dimensión 
print(x [:,  1 ,  1 ])
# Obtener el índice 0 de la dimensión 0 y 1 y todos los valores de la dimensión 2 
print(x [ 0 ,  0 ,  :])  # igual que x[0][0]
