<?php

// Generated from spec/openapi.json by codegen. Do not edit.

declare(strict_types=1);

namespace Reportei\Connect\Generated\Resources;

use Reportei\Connect\Core\ApiResource;

/**
 * Publishing posts to your customers' accounts: Instagram, Facebook, Threads, LinkedIn, Pinterest,
 * YouTube and TikTok.
 */
final class Posts extends ApiResource
{
    /**
     * Lists the posts of all your customers
     *
     * Your account overview: the posts of all your customers, most recent first, with just the API
     * key, no `x-customer-token`. `customer` and `customer_integration` narrow the list; filters
     * combine.
     *
     * GET /merchants/posts
     *
     * @param array{
     *     customer?: string,
     *     customer_integration?: string,
     *     external_reference?: string,
     *     status?: 'created'|'publishing'|'published'|'failed',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         uuid: string,
     *         customer_uuid?: string|null,
     *         external_reference: string,
     *         integration_slug: string,
     *         source_id: string,
     *         source_name: string,
     *         format: 'feed'|'reels'|'story'|'shorts'|'photo',
     *         caption: string|null,
     *         status: 'created'|'publishing'|'published'|'failed',
     *         permalink: string|null,
     *         publishing: array{
     *             status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *             external_id: string|null,
     *             error: array{
     *                 code: string,
     *                 message: string|null
     *             }|null,
     *             published_at?: string|null
     *         }|null,
     *         media: list<array{
     *             position: int,
     *             type: 'image'|'video'|'document',
     *             url: string,
     *             alt_text: string|null,
     *             user_tags: list<array{
     *                 username: string,
     *                 x?: int|float,
     *                 y?: int|float
     *             }>|null,
     *             publishing: array{
     *                 status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *                 external_id: string|null,
     *                 error: array{
     *                     code: string,
     *                     message: string|null
     *                 }|null,
     *                 published_at?: string|null
     *             }|null
     *         }>,
     *         instagram?: array{
     *             collaborators?: list<string>,
     *             location_id?: string,
     *             share_to_feed?: bool,
     *             cover_url?: string,
     *             audio_id?: string,
     *             audio_volume?: int,
     *             video_volume?: int,
     *             trial_graduation_strategy?: 'MANUAL'|'SS_PERFORMANCE',
     *             first_comment?: string,
     *             comments_disabled?: bool,
     *             is_ai_generated?: bool
     *         }|null,
     *         facebook?: array{
     *             link?: string,
     *             title?: string,
     *             cover_url?: string,
     *             is_ai_generated?: bool,
     *             call_to_action?: 'LEARN_MORE'|'SIGN_UP'|'DOWNLOAD'|'BOOK_TRAVEL'|'WATCH_MORE',
     *             link_cards?: list<array{
     *                 link: string,
     *                 image_url: string,
     *                 title?: string
     *             }>,
     *             targeting?: array{
     *                 countries?: list<string>,
     *                 age_min?: int
     *             }
     *         }|null,
     *         threads?: array{
     *             reply_control?: 'everyone'|'accounts_you_follow'|'mentioned_only'|'parent_post_author_only'|'followers_only',
     *             link_attachment?: string,
     *             topic_tag?: string,
     *             first_comment?: string,
     *             is_ghost_post?: bool,
     *             is_made_with_ai?: bool,
     *             enable_reply_approvals?: bool,
     *             is_spoiler_media?: bool,
     *             allowlisted_country_codes?: list<string>,
     *             text_entities?: list<array{
     *                 entity_type?: 'SPOILER',
     *                 offset: int,
     *                 length: int
     *             }>,
     *             poll_attachment?: array{
     *                 option_a: string,
     *                 option_b: string,
     *                 option_c?: string,
     *                 option_d?: string
     *             },
     *             text_attachment?: array{
     *                 plaintext: string,
     *                 link_attachment_url?: string
     *             }
     *         }|null,
     *         linkedin?: array{
     *             title?: string,
     *             cover_url?: string,
     *             poll?: array{
     *                 question: string,
     *                 options: list<string>,
     *                 duration: 'ONE_DAY'|'THREE_DAYS'|'SEVEN_DAYS'|'FOURTEEN_DAYS'
     *             },
     *             first_comment?: string,
     *             comments_disabled?: bool
     *         }|null,
     *         pinterest?: array{
     *             board_id?: string,
     *             board_section_id?: string,
     *             title?: string,
     *             link?: string,
     *             cover_url?: string,
     *             is_ai_generated?: bool
     *         }|null,
     *         youtube?: array{
     *             title?: string,
     *             privacy_status?: 'public'|'unlisted'|'private',
     *             category_id?: string,
     *             tags?: list<string>,
     *             made_for_kids?: bool,
     *             notify_subscribers?: bool,
     *             cover_url?: string,
     *             contains_synthetic_media?: bool,
     *             license?: 'youtube'|'creativeCommon',
     *             embeddable?: bool,
     *             public_stats_viewable?: bool,
     *             has_paid_product_placement?: bool,
     *             default_language?: string,
     *             recording_date?: string,
     *             localizations?: array<string, array{
     *                 title: string,
     *                 description?: string
     *             }>
     *         }|null,
     *         created_at: string,
     *         tiktok?: array{
     *             privacy_level?: 'PUBLIC_TO_EVERYONE'|'MUTUAL_FOLLOW_FRIENDS'|'FOLLOWER_OF_CREATOR'|'SELF_ONLY',
     *             disable_comment?: bool,
     *             disable_duet?: bool,
     *             disable_stitch?: bool,
     *             brand_content?: bool,
     *             brand_organic?: bool,
     *             ai_generated?: bool,
     *             title?: string,
     *             cover_timestamp_ms?: int,
     *             cover_url?: string,
     *             auto_add_music?: bool,
     *             photo_cover_index?: int,
     *             music_sound_id?: string,
     *             music_sound_volume?: int,
     *             original_sound_volume?: int,
     *             music_sound_start?: int,
     *             music_sound_end?: int
     *         }|null,
     *         google_my_business?: array{
     *             topic_type?: 'STANDARD'|'EVENT'|'OFFER',
     *             language_code?: string,
     *             title?: string,
     *             start_date?: string,
     *             start_time?: string,
     *             end_date?: string,
     *             end_time?: string,
     *             coupon_code?: string,
     *             redeem_online_url?: string,
     *             terms_conditions?: string,
     *             cta_type?: 'BOOK'|'ORDER'|'SHOP'|'LEARN_MORE'|'SIGN_UP'|'CALL',
     *             cta_url?: string
     *         }|null
     *     }>,
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page: int,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total: int,
     *         sortBy?: string|null,
     *         descending?: bool|string
     *     }
     * } ListMerchantPostsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantPosts(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/merchants/posts', 'query' => ['customer', 'customer_integration', 'external_reference', 'status', 'per_page', 'page'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => false],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listMerchantPosts()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer?: string,
     *     customer_integration?: string,
     *     external_reference?: string,
     *     status?: 'created'|'publishing'|'published'|'failed',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     uuid: string,
     *     customer_uuid?: string|null,
     *     external_reference: string,
     *     integration_slug: string,
     *     source_id: string,
     *     source_name: string,
     *     format: 'feed'|'reels'|'story'|'shorts'|'photo',
     *     caption: string|null,
     *     status: 'created'|'publishing'|'published'|'failed',
     *     permalink: string|null,
     *     publishing: array{
     *         status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *         external_id: string|null,
     *         error: array{
     *             code: string,
     *             message: string|null
     *         }|null,
     *         published_at?: string|null
     *     }|null,
     *     media: list<array{
     *         position: int,
     *         type: 'image'|'video'|'document',
     *         url: string,
     *         alt_text: string|null,
     *         user_tags: list<array{
     *             username: string,
     *             x?: int|float,
     *             y?: int|float
     *         }>|null,
     *         publishing: array{
     *             status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *             external_id: string|null,
     *             error: array{
     *                 code: string,
     *                 message: string|null
     *             }|null,
     *             published_at?: string|null
     *         }|null
     *     }>,
     *     instagram?: array{
     *         collaborators?: list<string>,
     *         location_id?: string,
     *         share_to_feed?: bool,
     *         cover_url?: string,
     *         audio_id?: string,
     *         audio_volume?: int,
     *         video_volume?: int,
     *         trial_graduation_strategy?: 'MANUAL'|'SS_PERFORMANCE',
     *         first_comment?: string,
     *         comments_disabled?: bool,
     *         is_ai_generated?: bool
     *     }|null,
     *     facebook?: array{
     *         link?: string,
     *         title?: string,
     *         cover_url?: string,
     *         is_ai_generated?: bool,
     *         call_to_action?: 'LEARN_MORE'|'SIGN_UP'|'DOWNLOAD'|'BOOK_TRAVEL'|'WATCH_MORE',
     *         link_cards?: list<array{
     *             link: string,
     *             image_url: string,
     *             title?: string
     *         }>,
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int
     *         }
     *     }|null,
     *     threads?: array{
     *         reply_control?: 'everyone'|'accounts_you_follow'|'mentioned_only'|'parent_post_author_only'|'followers_only',
     *         link_attachment?: string,
     *         topic_tag?: string,
     *         first_comment?: string,
     *         is_ghost_post?: bool,
     *         is_made_with_ai?: bool,
     *         enable_reply_approvals?: bool,
     *         is_spoiler_media?: bool,
     *         allowlisted_country_codes?: list<string>,
     *         text_entities?: list<array{
     *             entity_type?: 'SPOILER',
     *             offset: int,
     *             length: int
     *         }>,
     *         poll_attachment?: array{
     *             option_a: string,
     *             option_b: string,
     *             option_c?: string,
     *             option_d?: string
     *         },
     *         text_attachment?: array{
     *             plaintext: string,
     *             link_attachment_url?: string
     *         }
     *     }|null,
     *     linkedin?: array{
     *         title?: string,
     *         cover_url?: string,
     *         poll?: array{
     *             question: string,
     *             options: list<string>,
     *             duration: 'ONE_DAY'|'THREE_DAYS'|'SEVEN_DAYS'|'FOURTEEN_DAYS'
     *         },
     *         first_comment?: string,
     *         comments_disabled?: bool
     *     }|null,
     *     pinterest?: array{
     *         board_id?: string,
     *         board_section_id?: string,
     *         title?: string,
     *         link?: string,
     *         cover_url?: string,
     *         is_ai_generated?: bool
     *     }|null,
     *     youtube?: array{
     *         title?: string,
     *         privacy_status?: 'public'|'unlisted'|'private',
     *         category_id?: string,
     *         tags?: list<string>,
     *         made_for_kids?: bool,
     *         notify_subscribers?: bool,
     *         cover_url?: string,
     *         contains_synthetic_media?: bool,
     *         license?: 'youtube'|'creativeCommon',
     *         embeddable?: bool,
     *         public_stats_viewable?: bool,
     *         has_paid_product_placement?: bool,
     *         default_language?: string,
     *         recording_date?: string,
     *         localizations?: array<string, array{
     *             title: string,
     *             description?: string
     *         }>
     *     }|null,
     *     created_at: string,
     *     tiktok?: array{
     *         privacy_level?: 'PUBLIC_TO_EVERYONE'|'MUTUAL_FOLLOW_FRIENDS'|'FOLLOWER_OF_CREATOR'|'SELF_ONLY',
     *         disable_comment?: bool,
     *         disable_duet?: bool,
     *         disable_stitch?: bool,
     *         brand_content?: bool,
     *         brand_organic?: bool,
     *         ai_generated?: bool,
     *         title?: string,
     *         cover_timestamp_ms?: int,
     *         cover_url?: string,
     *         auto_add_music?: bool,
     *         photo_cover_index?: int,
     *         music_sound_id?: string,
     *         music_sound_volume?: int,
     *         original_sound_volume?: int,
     *         music_sound_start?: int,
     *         music_sound_end?: int
     *     }|null,
     *     google_my_business?: array{
     *         topic_type?: 'STANDARD'|'EVENT'|'OFFER',
     *         language_code?: string,
     *         title?: string,
     *         start_date?: string,
     *         start_time?: string,
     *         end_date?: string,
     *         end_time?: string,
     *         coupon_code?: string,
     *         redeem_online_url?: string,
     *         terms_conditions?: string,
     *         cta_type?: 'BOOK'|'ORDER'|'SHOP'|'LEARN_MORE'|'SIGN_UP'|'CALL',
     *         cta_url?: string
     *     }|null
     * }> PostsPost items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listMerchantPostsAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listMerchantPosts([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Lists the customer's posts
     *
     * All of the customer's posts, most recent first. Filters are optional and combine.
     *
     * GET /posts
     *
     * @param array{
     *     customer_integration?: string,
     *     external_reference?: string,
     *     status?: 'created'|'publishing'|'published'|'failed',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     data: list<array{
     *         uuid: string,
     *         customer_uuid?: string|null,
     *         external_reference: string,
     *         integration_slug: string,
     *         source_id: string,
     *         source_name: string,
     *         format: 'feed'|'reels'|'story'|'shorts'|'photo',
     *         caption: string|null,
     *         status: 'created'|'publishing'|'published'|'failed',
     *         permalink: string|null,
     *         publishing: array{
     *             status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *             external_id: string|null,
     *             error: array{
     *                 code: string,
     *                 message: string|null
     *             }|null,
     *             published_at?: string|null
     *         }|null,
     *         media: list<array{
     *             position: int,
     *             type: 'image'|'video'|'document',
     *             url: string,
     *             alt_text: string|null,
     *             user_tags: list<array{
     *                 username: string,
     *                 x?: int|float,
     *                 y?: int|float
     *             }>|null,
     *             publishing: array{
     *                 status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *                 external_id: string|null,
     *                 error: array{
     *                     code: string,
     *                     message: string|null
     *                 }|null,
     *                 published_at?: string|null
     *             }|null
     *         }>,
     *         instagram?: array{
     *             collaborators?: list<string>,
     *             location_id?: string,
     *             share_to_feed?: bool,
     *             cover_url?: string,
     *             audio_id?: string,
     *             audio_volume?: int,
     *             video_volume?: int,
     *             trial_graduation_strategy?: 'MANUAL'|'SS_PERFORMANCE',
     *             first_comment?: string,
     *             comments_disabled?: bool,
     *             is_ai_generated?: bool
     *         }|null,
     *         facebook?: array{
     *             link?: string,
     *             title?: string,
     *             cover_url?: string,
     *             is_ai_generated?: bool,
     *             call_to_action?: 'LEARN_MORE'|'SIGN_UP'|'DOWNLOAD'|'BOOK_TRAVEL'|'WATCH_MORE',
     *             link_cards?: list<array{
     *                 link: string,
     *                 image_url: string,
     *                 title?: string
     *             }>,
     *             targeting?: array{
     *                 countries?: list<string>,
     *                 age_min?: int
     *             }
     *         }|null,
     *         threads?: array{
     *             reply_control?: 'everyone'|'accounts_you_follow'|'mentioned_only'|'parent_post_author_only'|'followers_only',
     *             link_attachment?: string,
     *             topic_tag?: string,
     *             first_comment?: string,
     *             is_ghost_post?: bool,
     *             is_made_with_ai?: bool,
     *             enable_reply_approvals?: bool,
     *             is_spoiler_media?: bool,
     *             allowlisted_country_codes?: list<string>,
     *             text_entities?: list<array{
     *                 entity_type?: 'SPOILER',
     *                 offset: int,
     *                 length: int
     *             }>,
     *             poll_attachment?: array{
     *                 option_a: string,
     *                 option_b: string,
     *                 option_c?: string,
     *                 option_d?: string
     *             },
     *             text_attachment?: array{
     *                 plaintext: string,
     *                 link_attachment_url?: string
     *             }
     *         }|null,
     *         linkedin?: array{
     *             title?: string,
     *             cover_url?: string,
     *             poll?: array{
     *                 question: string,
     *                 options: list<string>,
     *                 duration: 'ONE_DAY'|'THREE_DAYS'|'SEVEN_DAYS'|'FOURTEEN_DAYS'
     *             },
     *             first_comment?: string,
     *             comments_disabled?: bool
     *         }|null,
     *         pinterest?: array{
     *             board_id?: string,
     *             board_section_id?: string,
     *             title?: string,
     *             link?: string,
     *             cover_url?: string,
     *             is_ai_generated?: bool
     *         }|null,
     *         youtube?: array{
     *             title?: string,
     *             privacy_status?: 'public'|'unlisted'|'private',
     *             category_id?: string,
     *             tags?: list<string>,
     *             made_for_kids?: bool,
     *             notify_subscribers?: bool,
     *             cover_url?: string,
     *             contains_synthetic_media?: bool,
     *             license?: 'youtube'|'creativeCommon',
     *             embeddable?: bool,
     *             public_stats_viewable?: bool,
     *             has_paid_product_placement?: bool,
     *             default_language?: string,
     *             recording_date?: string,
     *             localizations?: array<string, array{
     *                 title: string,
     *                 description?: string
     *             }>
     *         }|null,
     *         created_at: string,
     *         tiktok?: array{
     *             privacy_level?: 'PUBLIC_TO_EVERYONE'|'MUTUAL_FOLLOW_FRIENDS'|'FOLLOWER_OF_CREATOR'|'SELF_ONLY',
     *             disable_comment?: bool,
     *             disable_duet?: bool,
     *             disable_stitch?: bool,
     *             brand_content?: bool,
     *             brand_organic?: bool,
     *             ai_generated?: bool,
     *             title?: string,
     *             cover_timestamp_ms?: int,
     *             cover_url?: string,
     *             auto_add_music?: bool,
     *             photo_cover_index?: int,
     *             music_sound_id?: string,
     *             music_sound_volume?: int,
     *             original_sound_volume?: int,
     *             music_sound_start?: int,
     *             music_sound_end?: int
     *         }|null,
     *         google_my_business?: array{
     *             topic_type?: 'STANDARD'|'EVENT'|'OFFER',
     *             language_code?: string,
     *             title?: string,
     *             start_date?: string,
     *             start_time?: string,
     *             end_date?: string,
     *             end_time?: string,
     *             coupon_code?: string,
     *             redeem_online_url?: string,
     *             terms_conditions?: string,
     *             cta_type?: 'BOOK'|'ORDER'|'SHOP'|'LEARN_MORE'|'SIGN_UP'|'CALL',
     *             cta_url?: string
     *         }|null
     *     }>,
     *     meta: array{
     *         current_page: int,
     *         from?: int|null,
     *         last_page: int,
     *         path: string,
     *         per_page: int,
     *         to?: int|null,
     *         total: int,
     *         sortBy?: string|null,
     *         descending?: bool|string
     *     }
     * } ListPostsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listPosts(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts', 'query' => ['customer_integration', 'external_reference', 'status', 'per_page', 'page'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listPosts()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration?: string,
     *     external_reference?: string,
     *     status?: 'created'|'publishing'|'published'|'failed',
     *     per_page?: int,
     *     page?: int
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     uuid: string,
     *     customer_uuid?: string|null,
     *     external_reference: string,
     *     integration_slug: string,
     *     source_id: string,
     *     source_name: string,
     *     format: 'feed'|'reels'|'story'|'shorts'|'photo',
     *     caption: string|null,
     *     status: 'created'|'publishing'|'published'|'failed',
     *     permalink: string|null,
     *     publishing: array{
     *         status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *         external_id: string|null,
     *         error: array{
     *             code: string,
     *             message: string|null
     *         }|null,
     *         published_at?: string|null
     *     }|null,
     *     media: list<array{
     *         position: int,
     *         type: 'image'|'video'|'document',
     *         url: string,
     *         alt_text: string|null,
     *         user_tags: list<array{
     *             username: string,
     *             x?: int|float,
     *             y?: int|float
     *         }>|null,
     *         publishing: array{
     *             status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *             external_id: string|null,
     *             error: array{
     *                 code: string,
     *                 message: string|null
     *             }|null,
     *             published_at?: string|null
     *         }|null
     *     }>,
     *     instagram?: array{
     *         collaborators?: list<string>,
     *         location_id?: string,
     *         share_to_feed?: bool,
     *         cover_url?: string,
     *         audio_id?: string,
     *         audio_volume?: int,
     *         video_volume?: int,
     *         trial_graduation_strategy?: 'MANUAL'|'SS_PERFORMANCE',
     *         first_comment?: string,
     *         comments_disabled?: bool,
     *         is_ai_generated?: bool
     *     }|null,
     *     facebook?: array{
     *         link?: string,
     *         title?: string,
     *         cover_url?: string,
     *         is_ai_generated?: bool,
     *         call_to_action?: 'LEARN_MORE'|'SIGN_UP'|'DOWNLOAD'|'BOOK_TRAVEL'|'WATCH_MORE',
     *         link_cards?: list<array{
     *             link: string,
     *             image_url: string,
     *             title?: string
     *         }>,
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int
     *         }
     *     }|null,
     *     threads?: array{
     *         reply_control?: 'everyone'|'accounts_you_follow'|'mentioned_only'|'parent_post_author_only'|'followers_only',
     *         link_attachment?: string,
     *         topic_tag?: string,
     *         first_comment?: string,
     *         is_ghost_post?: bool,
     *         is_made_with_ai?: bool,
     *         enable_reply_approvals?: bool,
     *         is_spoiler_media?: bool,
     *         allowlisted_country_codes?: list<string>,
     *         text_entities?: list<array{
     *             entity_type?: 'SPOILER',
     *             offset: int,
     *             length: int
     *         }>,
     *         poll_attachment?: array{
     *             option_a: string,
     *             option_b: string,
     *             option_c?: string,
     *             option_d?: string
     *         },
     *         text_attachment?: array{
     *             plaintext: string,
     *             link_attachment_url?: string
     *         }
     *     }|null,
     *     linkedin?: array{
     *         title?: string,
     *         cover_url?: string,
     *         poll?: array{
     *             question: string,
     *             options: list<string>,
     *             duration: 'ONE_DAY'|'THREE_DAYS'|'SEVEN_DAYS'|'FOURTEEN_DAYS'
     *         },
     *         first_comment?: string,
     *         comments_disabled?: bool
     *     }|null,
     *     pinterest?: array{
     *         board_id?: string,
     *         board_section_id?: string,
     *         title?: string,
     *         link?: string,
     *         cover_url?: string,
     *         is_ai_generated?: bool
     *     }|null,
     *     youtube?: array{
     *         title?: string,
     *         privacy_status?: 'public'|'unlisted'|'private',
     *         category_id?: string,
     *         tags?: list<string>,
     *         made_for_kids?: bool,
     *         notify_subscribers?: bool,
     *         cover_url?: string,
     *         contains_synthetic_media?: bool,
     *         license?: 'youtube'|'creativeCommon',
     *         embeddable?: bool,
     *         public_stats_viewable?: bool,
     *         has_paid_product_placement?: bool,
     *         default_language?: string,
     *         recording_date?: string,
     *         localizations?: array<string, array{
     *             title: string,
     *             description?: string
     *         }>
     *     }|null,
     *     created_at: string,
     *     tiktok?: array{
     *         privacy_level?: 'PUBLIC_TO_EVERYONE'|'MUTUAL_FOLLOW_FRIENDS'|'FOLLOWER_OF_CREATOR'|'SELF_ONLY',
     *         disable_comment?: bool,
     *         disable_duet?: bool,
     *         disable_stitch?: bool,
     *         brand_content?: bool,
     *         brand_organic?: bool,
     *         ai_generated?: bool,
     *         title?: string,
     *         cover_timestamp_ms?: int,
     *         cover_url?: string,
     *         auto_add_music?: bool,
     *         photo_cover_index?: int,
     *         music_sound_id?: string,
     *         music_sound_volume?: int,
     *         original_sound_volume?: int,
     *         music_sound_start?: int,
     *         music_sound_end?: int
     *     }|null,
     *     google_my_business?: array{
     *         topic_type?: 'STANDARD'|'EVENT'|'OFFER',
     *         language_code?: string,
     *         title?: string,
     *         start_date?: string,
     *         start_time?: string,
     *         end_date?: string,
     *         end_time?: string,
     *         coupon_code?: string,
     *         redeem_online_url?: string,
     *         terms_conditions?: string,
     *         cta_type?: 'BOOK'|'ORDER'|'SHOP'|'LEARN_MORE'|'SIGN_UP'|'CALL',
     *         cta_url?: string
     *     }|null
     * }> PostsPost items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listPostsAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'page'],
            fn (array $page): mixed => $this->listPosts([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * Publishes a post
     *
     * Saves the post and queues the publishing. Responds `202` with the post in `created`. Track it
     * via `GET /posts/{uuid}`.
     *
     * POST /posts
     *
     * @param array{
     *     customer_integration?: string,
     *     integration_slug?: 'instagram'|'instagram_business'|'facebook'|'threads'|'linkedin'|'linkedin_personal'|'pinterest'|'youtube'|'tiktok'|'tiktok_business'|'google_my_business',
     *     source_name?: string,
     *     source_id?: string|null,
     *     external_reference: string,
     *     format: 'feed'|'reels'|'story'|'shorts'|'photo',
     *     caption?: string|null,
     *     media?: list<array{
     *         type: 'image'|'video'|'document',
     *         url: string,
     *         alt_text?: string|null,
     *         user_tags?: list<array{
     *             username: string,
     *             x?: int|float,
     *             y?: int|float
     *         }>|null
     *     }>,
     *     instagram?: array{
     *         collaborators?: list<string>,
     *         location_id?: string,
     *         share_to_feed?: bool,
     *         cover_url?: string,
     *         audio_id?: string,
     *         audio_volume?: int,
     *         video_volume?: int,
     *         trial_graduation_strategy?: 'MANUAL'|'SS_PERFORMANCE',
     *         first_comment?: string,
     *         comments_disabled?: bool,
     *         is_ai_generated?: bool
     *     },
     *     facebook?: array{
     *         link?: string,
     *         title?: string,
     *         cover_url?: string,
     *         is_ai_generated?: bool,
     *         call_to_action?: 'LEARN_MORE'|'SIGN_UP'|'DOWNLOAD'|'BOOK_TRAVEL'|'WATCH_MORE',
     *         link_cards?: list<array{
     *             link: string,
     *             image_url: string,
     *             title?: string
     *         }>,
     *         targeting?: array{
     *             countries?: list<string>,
     *             age_min?: int
     *         }
     *     },
     *     threads?: array{
     *         reply_control?: 'everyone'|'accounts_you_follow'|'mentioned_only'|'parent_post_author_only'|'followers_only',
     *         link_attachment?: string,
     *         topic_tag?: string,
     *         first_comment?: string,
     *         is_ghost_post?: bool,
     *         is_made_with_ai?: bool,
     *         enable_reply_approvals?: bool,
     *         is_spoiler_media?: bool,
     *         allowlisted_country_codes?: list<string>,
     *         text_entities?: list<array{
     *             entity_type?: 'SPOILER',
     *             offset: int,
     *             length: int
     *         }>,
     *         poll_attachment?: array{
     *             option_a: string,
     *             option_b: string,
     *             option_c?: string,
     *             option_d?: string
     *         },
     *         text_attachment?: array{
     *             plaintext: string,
     *             link_attachment_url?: string
     *         }
     *     },
     *     linkedin?: array{
     *         title?: string,
     *         cover_url?: string,
     *         poll?: array{
     *             question: string,
     *             options: list<string>,
     *             duration: 'ONE_DAY'|'THREE_DAYS'|'SEVEN_DAYS'|'FOURTEEN_DAYS'
     *         },
     *         first_comment?: string,
     *         comments_disabled?: bool
     *     },
     *     pinterest?: array{
     *         board_id?: string,
     *         board_section_id?: string,
     *         title?: string,
     *         link?: string,
     *         cover_url?: string,
     *         is_ai_generated?: bool
     *     },
     *     youtube?: array{
     *         title?: string,
     *         privacy_status?: 'public'|'unlisted'|'private',
     *         category_id?: string,
     *         tags?: list<string>,
     *         made_for_kids?: bool,
     *         notify_subscribers?: bool,
     *         cover_url?: string,
     *         contains_synthetic_media?: bool,
     *         license?: 'youtube'|'creativeCommon',
     *         embeddable?: bool,
     *         public_stats_viewable?: bool,
     *         has_paid_product_placement?: bool,
     *         default_language?: string,
     *         recording_date?: string,
     *         localizations?: array<string, array{
     *             title: string,
     *             description?: string
     *         }>
     *     },
     *     tiktok?: array{
     *         privacy_level?: 'PUBLIC_TO_EVERYONE'|'MUTUAL_FOLLOW_FRIENDS'|'FOLLOWER_OF_CREATOR'|'SELF_ONLY',
     *         disable_comment?: bool,
     *         disable_duet?: bool,
     *         disable_stitch?: bool,
     *         brand_content?: bool,
     *         brand_organic?: bool,
     *         ai_generated?: bool,
     *         title?: string,
     *         cover_timestamp_ms?: int,
     *         cover_url?: string,
     *         auto_add_music?: bool,
     *         photo_cover_index?: int,
     *         music_sound_id?: string,
     *         music_sound_volume?: int,
     *         original_sound_volume?: int,
     *         music_sound_start?: int,
     *         music_sound_end?: int
     *     },
     *     google_my_business?: array{
     *         topic_type?: 'STANDARD'|'EVENT'|'OFFER',
     *         language_code?: string,
     *         title?: string,
     *         start_date?: string,
     *         start_time?: string,
     *         end_date?: string,
     *         end_time?: string,
     *         coupon_code?: string,
     *         redeem_online_url?: string,
     *         terms_conditions?: string,
     *         cta_type?: 'BOOK'|'ORDER'|'SHOP'|'LEARN_MORE'|'SIGN_UP'|'CALL',
     *         cta_url?: string
     *     }
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     post: array{
     *         uuid: string,
     *         customer_uuid?: string|null,
     *         external_reference: string,
     *         integration_slug: string,
     *         source_id: string,
     *         source_name: string,
     *         format: 'feed'|'reels'|'story'|'shorts'|'photo',
     *         caption: string|null,
     *         status: 'created'|'publishing'|'published'|'failed',
     *         permalink: string|null,
     *         publishing: array{
     *             status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *             external_id: string|null,
     *             error: array{
     *                 code: string,
     *                 message: string|null
     *             }|null,
     *             published_at?: string|null
     *         }|null,
     *         media: list<array{
     *             position: int,
     *             type: 'image'|'video'|'document',
     *             url: string,
     *             alt_text: string|null,
     *             user_tags: list<array{
     *                 username: string,
     *                 x?: int|float,
     *                 y?: int|float
     *             }>|null,
     *             publishing: array{
     *                 status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *                 external_id: string|null,
     *                 error: array{
     *                     code: string,
     *                     message: string|null
     *                 }|null,
     *                 published_at?: string|null
     *             }|null
     *         }>,
     *         instagram?: array{
     *             collaborators?: list<string>,
     *             location_id?: string,
     *             share_to_feed?: bool,
     *             cover_url?: string,
     *             audio_id?: string,
     *             audio_volume?: int,
     *             video_volume?: int,
     *             trial_graduation_strategy?: 'MANUAL'|'SS_PERFORMANCE',
     *             first_comment?: string,
     *             comments_disabled?: bool,
     *             is_ai_generated?: bool
     *         }|null,
     *         facebook?: array{
     *             link?: string,
     *             title?: string,
     *             cover_url?: string,
     *             is_ai_generated?: bool,
     *             call_to_action?: 'LEARN_MORE'|'SIGN_UP'|'DOWNLOAD'|'BOOK_TRAVEL'|'WATCH_MORE',
     *             link_cards?: list<array{
     *                 link: string,
     *                 image_url: string,
     *                 title?: string
     *             }>,
     *             targeting?: array{
     *                 countries?: list<string>,
     *                 age_min?: int
     *             }
     *         }|null,
     *         threads?: array{
     *             reply_control?: 'everyone'|'accounts_you_follow'|'mentioned_only'|'parent_post_author_only'|'followers_only',
     *             link_attachment?: string,
     *             topic_tag?: string,
     *             first_comment?: string,
     *             is_ghost_post?: bool,
     *             is_made_with_ai?: bool,
     *             enable_reply_approvals?: bool,
     *             is_spoiler_media?: bool,
     *             allowlisted_country_codes?: list<string>,
     *             text_entities?: list<array{
     *                 entity_type?: 'SPOILER',
     *                 offset: int,
     *                 length: int
     *             }>,
     *             poll_attachment?: array{
     *                 option_a: string,
     *                 option_b: string,
     *                 option_c?: string,
     *                 option_d?: string
     *             },
     *             text_attachment?: array{
     *                 plaintext: string,
     *                 link_attachment_url?: string
     *             }
     *         }|null,
     *         linkedin?: array{
     *             title?: string,
     *             cover_url?: string,
     *             poll?: array{
     *                 question: string,
     *                 options: list<string>,
     *                 duration: 'ONE_DAY'|'THREE_DAYS'|'SEVEN_DAYS'|'FOURTEEN_DAYS'
     *             },
     *             first_comment?: string,
     *             comments_disabled?: bool
     *         }|null,
     *         pinterest?: array{
     *             board_id?: string,
     *             board_section_id?: string,
     *             title?: string,
     *             link?: string,
     *             cover_url?: string,
     *             is_ai_generated?: bool
     *         }|null,
     *         youtube?: array{
     *             title?: string,
     *             privacy_status?: 'public'|'unlisted'|'private',
     *             category_id?: string,
     *             tags?: list<string>,
     *             made_for_kids?: bool,
     *             notify_subscribers?: bool,
     *             cover_url?: string,
     *             contains_synthetic_media?: bool,
     *             license?: 'youtube'|'creativeCommon',
     *             embeddable?: bool,
     *             public_stats_viewable?: bool,
     *             has_paid_product_placement?: bool,
     *             default_language?: string,
     *             recording_date?: string,
     *             localizations?: array<string, array{
     *                 title: string,
     *                 description?: string
     *             }>
     *         }|null,
     *         created_at: string,
     *         tiktok?: array{
     *             privacy_level?: 'PUBLIC_TO_EVERYONE'|'MUTUAL_FOLLOW_FRIENDS'|'FOLLOWER_OF_CREATOR'|'SELF_ONLY',
     *             disable_comment?: bool,
     *             disable_duet?: bool,
     *             disable_stitch?: bool,
     *             brand_content?: bool,
     *             brand_organic?: bool,
     *             ai_generated?: bool,
     *             title?: string,
     *             cover_timestamp_ms?: int,
     *             cover_url?: string,
     *             auto_add_music?: bool,
     *             photo_cover_index?: int,
     *             music_sound_id?: string,
     *             music_sound_volume?: int,
     *             original_sound_volume?: int,
     *             music_sound_start?: int,
     *             music_sound_end?: int
     *         }|null,
     *         google_my_business?: array{
     *             topic_type?: 'STANDARD'|'EVENT'|'OFFER',
     *             language_code?: string,
     *             title?: string,
     *             start_date?: string,
     *             start_time?: string,
     *             end_date?: string,
     *             end_time?: string,
     *             coupon_code?: string,
     *             redeem_online_url?: string,
     *             terms_conditions?: string,
     *             cta_type?: 'BOOK'|'ORDER'|'SHOP'|'LEARN_MORE'|'SIGN_UP'|'CALL',
     *             cta_url?: string
     *         }|null
     *     }
     * } CreatePostResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createPost(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/posts', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => 'required', 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * A post and its publishing status
     *
     * `status` goes from `created` to `publishing` and ends in `published` (with `permalink`) or
     * `failed` (with `publishing.error`).
     *
     * GET /posts/{uuid}
     *
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     post: array{
     *         uuid: string,
     *         customer_uuid?: string|null,
     *         external_reference: string,
     *         integration_slug: string,
     *         source_id: string,
     *         source_name: string,
     *         format: 'feed'|'reels'|'story'|'shorts'|'photo',
     *         caption: string|null,
     *         status: 'created'|'publishing'|'published'|'failed',
     *         permalink: string|null,
     *         publishing: array{
     *             status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *             external_id: string|null,
     *             error: array{
     *                 code: string,
     *                 message: string|null
     *             }|null,
     *             published_at?: string|null
     *         }|null,
     *         media: list<array{
     *             position: int,
     *             type: 'image'|'video'|'document',
     *             url: string,
     *             alt_text: string|null,
     *             user_tags: list<array{
     *                 username: string,
     *                 x?: int|float,
     *                 y?: int|float
     *             }>|null,
     *             publishing: array{
     *                 status: 'pending'|'processing'|'ready'|'publishing'|'published'|'partially_published'|'failed',
     *                 external_id: string|null,
     *                 error: array{
     *                     code: string,
     *                     message: string|null
     *                 }|null,
     *                 published_at?: string|null
     *             }|null
     *         }>,
     *         instagram?: array{
     *             collaborators?: list<string>,
     *             location_id?: string,
     *             share_to_feed?: bool,
     *             cover_url?: string,
     *             audio_id?: string,
     *             audio_volume?: int,
     *             video_volume?: int,
     *             trial_graduation_strategy?: 'MANUAL'|'SS_PERFORMANCE',
     *             first_comment?: string,
     *             comments_disabled?: bool,
     *             is_ai_generated?: bool
     *         }|null,
     *         facebook?: array{
     *             link?: string,
     *             title?: string,
     *             cover_url?: string,
     *             is_ai_generated?: bool,
     *             call_to_action?: 'LEARN_MORE'|'SIGN_UP'|'DOWNLOAD'|'BOOK_TRAVEL'|'WATCH_MORE',
     *             link_cards?: list<array{
     *                 link: string,
     *                 image_url: string,
     *                 title?: string
     *             }>,
     *             targeting?: array{
     *                 countries?: list<string>,
     *                 age_min?: int
     *             }
     *         }|null,
     *         threads?: array{
     *             reply_control?: 'everyone'|'accounts_you_follow'|'mentioned_only'|'parent_post_author_only'|'followers_only',
     *             link_attachment?: string,
     *             topic_tag?: string,
     *             first_comment?: string,
     *             is_ghost_post?: bool,
     *             is_made_with_ai?: bool,
     *             enable_reply_approvals?: bool,
     *             is_spoiler_media?: bool,
     *             allowlisted_country_codes?: list<string>,
     *             text_entities?: list<array{
     *                 entity_type?: 'SPOILER',
     *                 offset: int,
     *                 length: int
     *             }>,
     *             poll_attachment?: array{
     *                 option_a: string,
     *                 option_b: string,
     *                 option_c?: string,
     *                 option_d?: string
     *             },
     *             text_attachment?: array{
     *                 plaintext: string,
     *                 link_attachment_url?: string
     *             }
     *         }|null,
     *         linkedin?: array{
     *             title?: string,
     *             cover_url?: string,
     *             poll?: array{
     *                 question: string,
     *                 options: list<string>,
     *                 duration: 'ONE_DAY'|'THREE_DAYS'|'SEVEN_DAYS'|'FOURTEEN_DAYS'
     *             },
     *             first_comment?: string,
     *             comments_disabled?: bool
     *         }|null,
     *         pinterest?: array{
     *             board_id?: string,
     *             board_section_id?: string,
     *             title?: string,
     *             link?: string,
     *             cover_url?: string,
     *             is_ai_generated?: bool
     *         }|null,
     *         youtube?: array{
     *             title?: string,
     *             privacy_status?: 'public'|'unlisted'|'private',
     *             category_id?: string,
     *             tags?: list<string>,
     *             made_for_kids?: bool,
     *             notify_subscribers?: bool,
     *             cover_url?: string,
     *             contains_synthetic_media?: bool,
     *             license?: 'youtube'|'creativeCommon',
     *             embeddable?: bool,
     *             public_stats_viewable?: bool,
     *             has_paid_product_placement?: bool,
     *             default_language?: string,
     *             recording_date?: string,
     *             localizations?: array<string, array{
     *                 title: string,
     *                 description?: string
     *             }>
     *         }|null,
     *         created_at: string,
     *         tiktok?: array{
     *             privacy_level?: 'PUBLIC_TO_EVERYONE'|'MUTUAL_FOLLOW_FRIENDS'|'FOLLOWER_OF_CREATOR'|'SELF_ONLY',
     *             disable_comment?: bool,
     *             disable_duet?: bool,
     *             disable_stitch?: bool,
     *             brand_content?: bool,
     *             brand_organic?: bool,
     *             ai_generated?: bool,
     *             title?: string,
     *             cover_timestamp_ms?: int,
     *             cover_url?: string,
     *             auto_add_music?: bool,
     *             photo_cover_index?: int,
     *             music_sound_id?: string,
     *             music_sound_volume?: int,
     *             original_sound_volume?: int,
     *             music_sound_start?: int,
     *             music_sound_end?: int
     *         }|null,
     *         google_my_business?: array{
     *             topic_type?: 'STANDARD'|'EVENT'|'OFFER',
     *             language_code?: string,
     *             title?: string,
     *             start_date?: string,
     *             start_time?: string,
     *             end_date?: string,
     *             end_time?: string,
     *             coupon_code?: string,
     *             redeem_online_url?: string,
     *             terms_conditions?: string,
     *             cta_type?: 'BOOK'|'ORDER'|'SHOP'|'LEARN_MORE'|'SIGN_UP'|'CALL',
     *             cta_url?: string
     *         }|null
     *     }
     * } ShowPostResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function showPost(string|int $uuid, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/{uuid}', 'query' => [], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['uuid' => $uuid],
            [],
            $options,
        );
    }

    /**
     * The Pinterest account's boards
     *
     * Read live from the network, all pages.
     *
     * GET /posts/pinterest/boards
     *
     * @param array{customer_integration?: string, source_name?: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     boards: list<array{
     *         id: string,
     *         name: string,
     *         description: string|null,
     *         privacy: string|null
     *     }>
     * } ListPinterestBoardsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listPinterestBoards(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/pinterest/boards', 'query' => ['customer_integration', 'source_name'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Creates a board in the Pinterest account
     *
     * Creates it on the network and returns the board, without storing anything in Connect.
     *
     * POST /posts/pinterest/boards
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     name: string,
     *     description?: string|null,
     *     privacy?: 'PUBLIC'|'PROTECTED'|'SECRET'|null
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     board: array{
     *         id: string,
     *         name: string,
     *         description: string|null,
     *         privacy: string|null
     *     }
     * } CreatePinterestBoardResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createPinterestBoard(array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/posts/pinterest/boards', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * A board's sections
     *
     * Read live from the network.
     *
     * GET /posts/pinterest/boards/{board_id}/sections
     *
     * @param array{customer_integration?: string, source_name?: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     sections: list<array{
     *         id: string,
     *         name: string
     *     }>
     * } ListPinterestBoardSectionsResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listPinterestBoardSections(string|int $boardId, array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/pinterest/boards/{board_id}/sections', 'query' => ['customer_integration', 'source_name'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['board_id' => $boardId],
            $params,
            $options,
        );
    }

    /**
     * Creates a section in a board
     *
     * Creates it on the network and returns the section, without storing anything in Connect.
     *
     * POST /posts/pinterest/boards/{board_id}/sections
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     name: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     section: array{
     *         id: string,
     *         name: string
     *     }
     * } CreatePinterestBoardSectionResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function createPinterestBoardSection(string|int $boardId, array $params, array $options = []): mixed
    {
        return $this->request(
            ['method' => 'POST', 'path' => '/posts/pinterest/boards/{board_id}/sections', 'query' => ['customer_integration'], 'body' => 'json', 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['board_id' => $boardId],
            $params,
            $options,
        );
    }

    /**
     * Licensed music for an Instagram Reel
     *
     * Searches the music Instagram applies to a Reel: any `id` here goes in `instagram.audio_id` of
     * `POST /posts`. Only licensed music, never original sounds, which Instagram drops when
     * publishing. Only on an `instagram_business` connection: an `instagram` connection (Instagram
     * Login) is refused with `audio_search_not_supported`. Read live from Instagram, 25 per page.
     *
     * GET /posts/instagram/audios
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     search?: string,
     *     after?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     audios: list<array{
     *         id: string,
     *         title: string|null,
     *         artist: string|null,
     *         duration_ms: int|null,
     *         cover_url: string|null,
     *         preview_url: string|null
     *     }>,
     *     next_cursor: string|null
     * } ListInstagramAudiosResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listInstagramAudios(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/instagram/audios', 'query' => ['customer_integration', 'source_name', 'search', 'after'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * Every item of {@see listInstagramAudios()}, fetching the next page as you iterate.
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     search?: string,
     *     after?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return \Generator<int, array{
     *     id: string,
     *     title: string|null,
     *     artist: string|null,
     *     duration_ms: int|null,
     *     cover_url: string|null,
     *     preview_url: string|null
     * }> ListInstagramAudiosResponseAudiosItem items.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listInstagramAudiosAll(array $params = [], array $options = []): \Generator
    {
        return $this->paginate(
            ['style' => 'cursor', 'param' => 'after', 'items' => 'audios', 'next' => ['next_cursor']],
            fn (array $page): mixed => $this->listInstagramAudios([...$params, ...$page], $options),
            $params,
        );
    }

    /**
     * The categories a YouTube video accepts
     *
     * Only assignable categories. Cached by region and language.
     *
     * GET /posts/youtube/categories
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     region_code?: string,
     *     hl?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     categories: list<array{
     *         id: string,
     *         title: string
     *     }>
     * } ListYouTubeCategoriesResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listYouTubeCategories(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/youtube/categories', 'query' => ['customer_integration', 'source_name', 'region_code', 'hl'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }

    /**
     * What a TikTok account allows to post
     *
     * Read live from TikTok. Check it before `POST /posts`: `privacy_level` must be one of
     * `privacy_level_options`, and what the account turned off (comments, duet, stitch) goes off when
     * publishing. With `customer_integration`, the connection must be of the `integration_slug` in the
     * path.
     *
     * GET /posts/{integration_slug}/creator-info
     *
     * @param array{customer_integration?: string, source_name?: string} $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     creator_info: array{
     *         privacy_level_options: list<string>,
     *         comment_disabled: bool,
     *         duet_disabled: bool,
     *         stitch_disabled: bool,
     *         max_video_post_duration_sec: int|null
     *     }
     * } GetTikTokCreatorInfoResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function getTikTokCreatorInfo(string|int $integrationSlug, array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/{integration_slug}/creator-info', 'query' => ['customer_integration', 'source_name'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            ['integration_slug' => $integrationSlug],
            $params,
            $options,
        );
    }

    /**
     * The music a TikTok Business video can use
     *
     * The trending tracks of TikTok's Commercial Music Library, read live and returned as TikTok lists
     * them. The `music_sound_id` of `POST /posts` is the track's
     * `full_duration_song_clip.song_clip_id`, not its `commercial_music_id`. `tiktok_business` only.
     *
     * GET /posts/tiktok_business/music
     *
     * @param array{
     *     customer_integration?: string,
     *     source_name?: string,
     *     genre?: string,
     *     country_code?: string,
     *     date_range?: string
     * } $params
     * @param array{idempotencyKey?: string, customerToken?: string, locale?: string, timeout?: float, maxRetries?: int, headers?: array<string, string>} $options
     * @return array{
     *     music: list<array{
     *         commercial_music_id?: string,
     *         full_duration_song_clip?: array{
     *             song_clip_id?: string
     *         }
     *     }>
     * } ListTikTokBusinessMusicResponse.
     *
     * @throws \Reportei\Connect\Exceptions\ApiException
     */
    public function listTikTokBusinessMusic(array $params = [], array $options = []): mixed
    {
        return $this->request(
            ['method' => 'GET', 'path' => '/posts/tiktok_business/music', 'query' => ['customer_integration', 'source_name', 'genre', 'country_code', 'date_range'], 'body' => null, 'files' => [], 'idempotency' => null, 'auth' => true, 'customerToken' => true],
            [],
            $params,
            $options,
        );
    }
}
