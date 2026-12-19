<?php

namespace App\Block\Type;

use App\Block\AbstractBlockType;
use App\Form\RichTextType;
use Symfony\Component\Form\Extension\Core\Type\ChoiceType;
use Symfony\Component\Form\Extension\Core\Type\TextType;
use Symfony\Component\Form\FormBuilderInterface;

class RichTextBlock extends AbstractBlockType
{
    public function getKey(): string
    {
        return 'rich_text';
    }

    public function getLabel(): string
    {
        return 'Texte libre';
    }

    public function getDescription(): string
    {
        return 'Section de texte HTML — mentions légales, contenu éditorial…';
    }

    public function buildForm(FormBuilderInterface $builder): void
    {
        $builder
            ->add('kicker', TextType::class, ['label' => 'Surtitre', 'required' => false])
            ->add('title', TextType::class, ['label' => 'Titre', 'required' => false])
            ->add('level', ChoiceType::class, [
                'label' => 'Niveau du titre',
                'required' => false,
                'choices' => ['Titre de la page (H1)' => 'h1', 'Section (H2)' => 'h2'],
                'placeholder' => false,
                'help' => 'H1 quand ce bloc porte le titre de la page — une seule fois par page.',
            ])
            ->add('content', RichTextType::class, [
                'label' => 'Contenu',
                'required' => false,
                'attr' => ['rows' => 12],
            ]);
    }

    public function getDefaultData(): array
    {
        return [
            'kicker' => '',
            'title' => 'Titre',
            'level' => 'h2',
            'content' => '<p>Votre contenu…</p>',
        ];
    }
}
