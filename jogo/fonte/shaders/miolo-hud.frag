#pragma header

// Interface (camHUD): so liga nos golpes grandes, por menos de meio segundo. 3 leituras de textura.

uniform vec4 uMosh;  // x = forca, y = semente, z = canal que escapa (0 azul, 1 verde), w = nada
uniform vec4 uCam;   // x = seno, y = cosseno da inclinacao, z = 1 / aproximacao, w = nada

float acaso(float n)
{
  n = fract(n * 0.1031);
  n *= n + 33.33;
  n *= n + n;
  return fract(n);
}

vec4 le(vec2 p)
{
  return sampleBitmapScreen(clamp(p / uScreenResolution, 0.001, 0.999));
}

void main()
{
  vec2 tela = uScreenResolution;
  vec2 q = (screenCoord - 0.5) * tela;
  q = vec2(q.x * uCam.y - q.y * uCam.x, q.x * uCam.x + q.y * uCam.y) * uCam.z + 0.5 * tela;

  // fatias de 18 px e de 60 px; a seta escorrega mas nunca sai da propria coluna
  float f = uMosh.x;
  float sem = uMosh.y * 17.0;
  float fina = floor(q.y / 18.0);
  float larga = floor(q.y / 60.0);
  float anda = 0.0;
  if (acaso(fina * 5.3 + sem) < f * 0.5) anda += floor((acaso(fina + sem * 2.3) - 0.5) * 12.0 * f) * 6.0;
  if (acaso(larga * 3.7 + sem) < f * 0.4) anda += floor((acaso(larga + sem * 1.7) - 0.5) * 10.0 * f) * 6.0;
  float fuga = (floor(acaso(larga * 2.1 + sem + 7.0) * 3.0) + 1.0) * 6.0 * f;

  vec4 a = le(q + vec2(anda, 0.0));
  vec4 b = le(q + vec2(anda + fuga, 0.0));
  vec4 c = le(q + vec2(anda - fuga, 0.0));
  // o canal que escapa mancha dos dois lados
  vec4 s = mix(vec4(a.r, a.g, b.b, max(a.a, b.a * 0.7)), vec4(c.r, b.g, c.b, max(a.a, max(b.a, c.a) * 0.7)), uMosh.z);
  gl_FragColor = vec4(min(s.rgb, vec3(s.a)), s.a);
}
