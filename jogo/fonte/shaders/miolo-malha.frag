#pragma header

// Malha do ambiente no modo varredura. A folha nao guarda cor: R = quando aquele ponto aparece (a linha se desenha sozinha), G = brilho, B = azul ou branco.

uniform vec4 uMalha; // x = quanto ja se desenhou, y = tremor (px da folha), z = tempo, w = brilho

void main()
{
  vec2 t = openfl_TextureSize;
  vec2 p = floor(openfl_TextureCoordv * t);
  vec2 treme = vec2(sin(p.y * 0.05 + uMalha.z * 5.1) + 0.6 * sin(p.y * 0.13 - uMalha.z * 3.7), sin(p.x * 0.042 - uMalha.z * 4.3) + 0.6 * sin(p.x * 0.11 + uMalha.z * 3.1));
  vec2 q = (p + floor(treme * uMalha.y + 0.5) + 0.5) / t;
  vec4 c = texture2D(bitmap, clamp(q, 0.0, 1.0));
  float falta = uMalha.x - c.r;
  float sai = step(0.5, c.a) * step(0.0, falta) * step(0.01, uMalha.x);
  float ponta = max(0.0, 1.0 - falta * 16.0);                                  // a ponta que esta riscando e mais clara
  float corre = max(0.0, 1.0 - abs(fract(p.x * 0.0021 + p.y * 0.0017 - uMalha.z * 0.11) - 0.5) * 18.0); // um pulso que passeia pela malha
  float a = min(1.0, (c.g * (0.62 + 0.55 * corre) + ponta * 0.8) * uMalha.w) * sai;
  gl_FragColor = vec4(mix(vec3(0.36, 0.66, 1.0), vec3(0.80, 0.89, 1.0), c.b) * a, a);
}
