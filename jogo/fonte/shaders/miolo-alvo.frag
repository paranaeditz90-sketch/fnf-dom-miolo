#pragma header

// Quem esta em cena visto pela varredura: copia do quadro dele com cor fria, contorno fino e uma linha que passa de cima a baixo. 1 texel = 1 pixel do desenho.

uniform vec4 uAlvo;   // x = quanto ja apareceu (de cima para baixo), y = onde esta a linha, z = clarao de quando a onda chega, w = tempo
uniform vec4 uQuadro; // x = topo e y = base do quadro na folha (0 a 1), z = quanto esta no escuro (1 = silhueta: so o contorno e a linha)

float luz(vec4 c)
{
  return dot(c.rgb, vec3(0.34, 0.5, 0.16));
}

void main()
{
  vec2 p = openfl_TextureCoordv;
  vec2 u = 1.0 / openfl_TextureSize;
  vec2 f = fract(p * openfl_TextureSize);
  vec4 c = texture2D(bitmap, p);
  vec4 e = texture2D(bitmap, p - vec2(u.x, 0.0));
  vec4 g = texture2D(bitmap, p + vec2(u.x, 0.0));
  vec4 a = texture2D(bitmap, p - vec2(0.0, u.y));
  vec4 b = texture2D(bitmap, p + vec2(0.0, u.y));
  vec4 lado = vec4(step(f.x, 0.26), step(0.74, f.x), step(f.y, 0.26), step(0.74, f.y));

  float l = luz(c);
  vec3 cor = mix(vec3(0.055, 0.080, 0.145), vec3(0.86, 0.93, 1.0), clamp(l * 1.25 - 0.02, 0.0, 1.0));
  cor = mix(cor, c.rgb * 1.15, 0.38);
  cor = mix(cor, vec3(0.010, 0.014, 0.030), uQuadro.z);

  // contorno por fora e, bem fraco, onde o desenho muda de cor por dentro (olho, curativo, risco)
  vec4 vazio = vec4(1.0) - step(0.5, vec4(e.a, g.a, a.a, b.a));
  float fio = min(1.0, dot(vazio, lado));
  vec4 salto = step(0.16, abs(vec4(luz(e), luz(g), luz(a), luz(b)) - l));
  float risco = min(1.0, dot(salto, lado)) * (1.0 - fio);
  cor = mix(cor, vec3(0.42, 0.74, 1.0), risco * 0.30 * (1.0 - uQuadro.z));

  float alto = (p.y - uQuadro.x) / max(uQuadro.y - uQuadro.x, 0.0001);
  float passa = max(0.0, 1.0 - abs(alto - uAlvo.y) * 26.0);
  float rabo = step(alto, uAlvo.y) * max(0.0, 1.0 - (uAlvo.y - alto) * 5.0);
  cor += vec3(0.20, 0.50, 0.95) * (passa * passa * 0.75 + rabo * 0.13);
  cor = mix(cor, vec3(0.55, 0.82, 1.0), uAlvo.z);
  cor = mix(cor, vec3(0.62, 0.84, 1.0), fio * (0.75 + 0.25 * passa));

  float aparece = step(0.5, c.a) * step(alto, uAlvo.x * 1.02);
  gl_FragColor = vec4(clamp(cor, 0.0, 1.0) * aparece, aparece);
}
