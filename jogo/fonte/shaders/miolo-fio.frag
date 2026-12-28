#pragma header

// Fio de luz: quem esta de frente para o clarao ganha a beirada dourada desse lado e escurece um pouco no resto. 1 texel da folha = 1 pixel do desenho.

uniform vec4 uFio; // x = lado da folha de onde vem a luz (1 esquerda, -1 direita), y = forca do fio, z = quanto o corpo escurece

void main()
{
  vec2 p = openfl_TextureCoordv;
  vec2 u = 1.0 / openfl_TextureSize;
  vec4 c = flixel_texture2D(bitmap, p);
  float um = texture2D(bitmap, p - vec2(u.x * uFio.x, 0.0)).a;
  float dois = texture2D(bitmap, p - vec2(u.x * 2.0 * uFio.x, 0.0)).a;
  float cima = texture2D(bitmap, p - vec2(0.0, u.y)).a;
  vec3 cor = c.rgb * mix(vec3(1.0), vec3(0.80, 0.74, 0.90), uFio.z);
  float fio = max(1.0 - step(0.5, um), 0.45 * (1.0 - step(0.5, cima)));
  float dentro = step(0.5, um) * (1.0 - step(0.5, dois));
  cor = mix(cor, vec3(1.0, 0.77, 0.38) * c.a, fio * uFio.y);
  cor = mix(cor, cor * vec3(1.35, 1.12, 0.9) + vec3(0.30, 0.17, 0.05) * c.a, dentro * uFio.y);
  gl_FragColor = vec4(cor, c.a);
}
