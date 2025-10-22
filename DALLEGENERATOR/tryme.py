import os
from openai import Image, openai
from config import key

openai.api_key = key
response = openai.Image.create(
  model="dall-e-3",
  prompt="a white siamese cat",
  size="1024x1024",
  quality="standard",
  n=1,
)

image_url = response['data'][0]['url']
print(image_url)

{created: 1720607191, data: Array(3)}
created
: 
1720607191
data
: 
Array(3)
0
: 
{url: 'https://oaidalleapiprodscus.blob.core.windows.net/…=YJhJbpe9JO8KmCLsu3KTyJo7Rdgoo%2BI1ZG8TOXdhaCk%3D'}
1
: 
{url: 'https://oaidalleapiprodscus.blob.core.windows.net/…=07s29dnrAs3Q%2BoAU7QYXuW0KTNd3wUfgqS1f53OF2dc%3D'}
2
: 
{url: 'https://oaidalleapiprodscus.blob.core.windows.net/…ig=yq0Wl9QBsLsB3ci/LzCrgZp9oUKMzx5xOfh2UegYnRk%3D'}
length
: 
3
[[Prototype]]
: 
Array(0)
[[Prototype]]
: 
Object
