#pragma header

// Modo varredura (menu de pausa): a onda sai do rosto do LM e o que ela ja passou fica frio, escuro e parado.
// 3 leituras de textura por pixel, sem laco. Com raio 0 e sopro 0 a imagem sai como entrou.
// Com LEVE ligado (menu ja aberto: a onda passou por tudo e nao ha sopro) sobra so o banho frio, com 1 leitura, e a imagem e a mesma.

uniform vec4 uOnda; // x,y = de onde sai (mundo), z = ate onde ja varreu, w = largura da frente
uniform vec4 uModo; // x = sopro (o tranco radial da entrada e da saida), y = quadro, z = quanto escurece longe do rosto, w = brilho da frente

float meio(vec2 a)
{
  a = floor(a);
  return fract(a.x * 0.5 + a.y * a.y * 0.75);
}

float trama(vec2 a)
{
  return meio(a * 0.5) * 0.25 + meio(a);
}

float acaso2(vec2 p)
{
  vec3 q = fract(vec3(p.xyx) * 0.1031);
  q += dot(q, q.yzx + 33.33);
  return fract((q.x + q.y) * q.z);
}

vec4 le(vec2 p)
{
  return sampleBitmapScreen(clamp(p, 0.001, 0.999));
}

void main()
{
  vec2 cel = floor(screenCoord * uScreenResolution / 3.0);
  float d = trama(cel);
  vec2 fora = screenCoord - 0.5;
#ifdef LEVE
  vec3 c = le(screenCoord).rgb;
#else
  vec2 mundo = uCameraBounds.xy + screenCoord * (uCameraBounds.zw - uCameraBounds.xy);
  vec2 bloco = floor(mundo / 8.0);
  vec2 rumo = bloco * 8.0 + 4.0 - uOnda.xy;
  float longe = length(rumo);

  // a frente da onda, comida em quadradinhos
  float passou = uOnda.z - longe - acaso2(bloco) * 90.0;
  float dentro = step(0.0, passou) * step(1.0, uOnda.z);
  float frente = dentro * clamp(1.0 - passou / uOnda.w, 0.0, 1.0);

  // ela empurra o que encontra; o sopro estica tudo para as beiradas, em reticula
  vec2 p = screenCoord - rumo / max(longe, 1.0) * frente * frente * 0.022 - fora * uModo.x * (0.2 + d) * 0.16;
  vec2 cor = fora * uModo.x * 0.045 + rumo / max(longe, 1.0) * frente * 0.004;
  vec3 c = vec3(le(p - cor).r, le(p).g, le(p + cor).b);
#endif

  // frio: quase sem cor, sombra azulada, claro que nao passa do meio (o texto fica por cima)
  float l = dot(c, vec3(0.32, 0.56, 0.12));
  l = l * (1.25 - 0.62 * l);
  vec3 frio = mix(vec3(0.030, 0.043, 0.075), vec3(0.47, 0.56, 0.72), l);
  frio = mix(frio, c * vec3(0.45, 0.5, 0.62), 0.18);
  float v = clamp(length(fora * vec2(1.0, 1.15)) * 1.5 - 0.28, 0.0, 1.0);
  frio *= 1.0 - floor(v * uModo.z * 8.0 + d) / 8.0;
  frio *= 1.0 - 0.38 * uModo.z * clamp(1.15 - screenCoord.x * 2.3, 0.0, 1.0); // o lado do texto
  frio *= 0.94 + 0.06 * step(0.5, fract(cel.x * 0.5)); // listrinha em pe, como visor

#ifdef LEVE
  gl_FragColor = vec4(clamp(frio, 0.0, 1.0), 1.0);
#else
  c = mix(c, frio, dentro);
  c += vec3(0.30, 0.62, 1.0) * floor(frente * frente * 5.0 + d) / 5.0 * uModo.w;
  gl_FragColor = vec4(clamp(c, 0.0, 1.0), 1.0);
#endif
}
