extends Node2D
# Escena principal de la animacion (animacion.tscn)
# Nodos esperados: AnimationPlayer y Titulo (Label)

@onready var anim: AnimationPlayer = $AnimationPlayer
@onready var titulo: Label = $Titulo


func _ready() -> void:
	_entrada_titulo()
	anim.animation_finished.connect(_al_terminar)


func _entrada_titulo() -> void:
	# Tween: el titulo aparece con fundido y cae con efecto elastico
	var destino := titulo.position.y
	titulo.modulate.a = 0.0
	var t := create_tween().set_parallel(true)
	t.tween_property(titulo, "modulate:a", 1.0, 0.5)
	t.tween_property(titulo, "position:y", destino, 1.2) \
		.from(destino - 160.0) \
		.set_trans(Tween.TRANS_ELASTIC) \
		.set_ease(Tween.EASE_OUT)


func _al_terminar(_nombre: StringName) -> void:
	# Con Movie Maker activo el juego se cierra solo al acabar la animacion,
	# de modo que los archivos grabados quedan completos.
	if OS.has_feature("movie"):
		get_tree().quit()
